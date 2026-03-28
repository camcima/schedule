import csv

import pulp

COURSES_FILE = "data/cmu_courses.csv"


# get course data from csv file
def get_course_data() -> list:
    """
    Reads course data from a CSV file and returns a list of dictionaries.
    Each dictionary contains information about a course, including its code,
    name, units, semesters offered, prerequisites, corequisites, and credit status.
    The semesters offered are represented as a list of lists, where each inner
    list contains the semesters in which the course is offered.
    """
    # Read the CSV file and parse the course data
    # into a list of dictionaries
    courses = []
    with open(COURSES_FILE, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # remove leading and trailing whitespace from each value
            row = {key: value.strip() for key, value in row.items()}

            # determine the semesters offered based on the seasons string
            # seasons is a string of 2 character codes, e.g. "SpFa"
            semesters_offered = []
            seasons = []
            for i in range(0, len(row["seasons"]), 2):
                seasons.append(row["seasons"][i : i + 2])
            for season in seasons:
                if season == "Sp":
                    semesters_offered.extend([2, 4, 6, 8])
                elif season == "Fa":
                    semesters_offered.extend([1, 3, 5, 7])

            # parse allowed semesters from concatenated string (e.g., "134" -> [1, 3, 4])
            allowed_semesters = []
            if row["allowed_semesters"]:
                allowed_semesters = [
                    int(char) for char in row["allowed_semesters"] if char.isdigit()
                ]

            courses.append(
                {
                    "code": row["code"],
                    "name": row["name"],
                    "units": int(row["units"]),
                    "semesters_offered": semesters_offered,
                    "prerequisites": row["prerequisites"].split("|")
                    if row["prerequisites"]
                    else [],
                    "corequisites": row["corequisites"].split("|") if row["corequisites"] else [],
                    "has_credit": int(row["has_credit"]) == 1,
                    "first_year": int(row["first_year"]) == 1,
                    "mcs_gened": int(row["mcs_gened"]) == 1,
                    "not_last_semester": int(row["not_last_semester"]) == 1,
                    "force_semester": int(row["force_semester"]),
                    "allowed_semesters": allowed_semesters,
                }
            )
    return courses


# define semesters
semesters = [1, 2, 3, 4, 5, 6, 7, 8]
semester_weights = {1: 8, 2: 8, 3: 6, 4: 6, 5: 4, 6: 4, 7: 2, 8: 1}

# get course data from csv file
course_data = get_course_data()

# get course codes from course data
courses = []
for course in course_data:
    courses.append(course["code"])

# get course units from course data
units = {}
for course in course_data:
    units[course["code"]] = course["units"]

# get course semesters offered from course data
semesters_offered = {}
for course in course_data:
    semesters_offered[course["code"]] = course["semesters_offered"]

# get course prerequisites from course data
prerequisites = {}
for course in course_data:
    prerequisites[course["code"]] = course["prerequisites"]

# get course corequisites from course data
corequisites = {}
for course in course_data:
    corequisites[course["code"]] = course["corequisites"]

# get course has credit from course data
has_credit = {}
for course in course_data:
    has_credit[course["code"]] = course["has_credit"]

# get course names from course data
course_names = {}
for course in course_data:
    course_names[course["code"]] = course["name"]

# get course first year from course data
is_first_year = {}
for course in course_data:
    is_first_year[course["code"]] = course["first_year"]

# get course mcs gened from course data
is_mcs_gened = {}
for course in course_data:
    is_mcs_gened[course["code"]] = course["mcs_gened"]

# get course not last semester from course data
not_last_semester = {}
for course in course_data:
    not_last_semester[course["code"]] = course["not_last_semester"]


# get course force semester from course data
force_semester = {}
for course in course_data:
    print(course)
    force_semester[course["code"]] = course["force_semester"]

# get course allowed semesters from course data
allowed_semesters = {}
for course in course_data:
    allowed_semesters[course["code"]] = course["allowed_semesters"]


def get_department(c) -> str:
    # c is something like "21-241" or "15-110"
    return c.split("-")[0]  # or c[:2] if strictly 2 digits


departments = {}
for c in courses:
    dept = get_department(c)
    departments[c] = dept


# semester load limits
max_units = 54
min_units = 36

prob = pulp.LpProblem("Course_Scheduling", pulp.LpMaximize)

# define the decision variables
x = pulp.LpVariable.dicts(
    "take",
    ((c, s) for c in courses for s in semesters),
    cat=pulp.LpBinary,
)

z = pulp.LpVariable("maxDeptClustering", lowBound=0, cat=pulp.LpInteger)

alpha = 100
all_depts = set(departments[c] for c in courses)

for d in all_depts:
    dept_d_courses = [c for c in courses if departments[c] == d]
    for s in semesters:
        prob += (
            pulp.lpSum(x[c, s] for c in dept_d_courses) <= z,
            f"Dept_{d}_Semester_{s}_BoundByZ",
        )

# define the objective function
front_load_expr = pulp.lpSum(
    semester_weights[s] * units[c] * x[(c, s)] for c in courses for s in semesters
)

prob += front_load_expr - alpha * z, "MaximizeFrontLoad_And_MinDeptClustering"

# define the constraints
# force semester constraints
for c in courses:
    if force_semester[c]:
        # Force the course to be taken in the specified semester
        for s in semesters:
            if s == force_semester[c]:
                prob += x[c, s] == 1, f"ForceSemester_{c}_in_{s}"
            else:
                prob += x[c, s] == 0, f"ForceSemester_{c}_not_in_{s}"

# each course can only be taken once
for c in courses:
    if has_credit[c]:
        # do not schedule a course if already have credit
        prob += pulp.lpSum(x[c, s] for s in semesters) == 0
    else:
        # must take every non-credited course exactly once
        prob += pulp.lpSum(x[c, s] for s in semesters) == 1

# semester offering constraints
for c in courses:
    if has_credit[c]:
        continue
    for s in semesters:
        if s not in semesters_offered[c]:
            print(f"Course {c} not offered in semester {s}")
            prob += x[c, s] == 0, f"Course_{c}_NotOffered_in_Semester_{s}"

# allowed semesters constraints
for c in courses:
    if has_credit[c]:
        continue
    # if allowed_semesters is empty, allow all semesters (no restriction)
    if allowed_semesters[c]:
        for s in semesters:
            if s not in allowed_semesters[c]:
                print(f"Course {c} not allowed in semester {s}")
                prob += x[c, s] == 0, f"Course_{c}_NotAllowed_in_Semester_{s}"

# first year course constraints
# first year courses must be taken in the first 2 semesters
for c in courses:
    if is_first_year[c]:
        prob += (
            pulp.lpSum(x[c, s] for s in semesters[2:]) == 0,
            f"FirstYearCourse_{c}_MustBeTaken_in_Semester_1_or_2",
        )

# not last semester constraints
# courses that are not allowed to be taken in the last semester
for c in courses:
    if not_last_semester[c]:
        prob += (
            pulp.lpSum(x[c, s] for s in semesters[-1:]) == 0,
            f"NotLastSemesterCourse_{c}_MustBeTaken_in_Semester_1_to_7",
        )


# mcs gened course constraints
# at least 3 mcs gened courses must be taken in the first 2 semesters
prob += (
    pulp.lpSum(x[c, s] for c in courses if is_mcs_gened[c] for s in semesters[:2]) >= 3,
    "AtLeast_3_MCSGenEd_Courses_in_Semester_1_or_2",
)

# prerequisite constraints
# if c2 requires c1, then the semester of c2 must be after the semester of c1
# or we must already have credit for c1
for c2 in courses:
    for c1 in prerequisites[c2]:
        if has_credit[c1]:
            continue
        for s1 in semesters:
            for s2 in semesters:
                if s2 <= s1:
                    prob += (
                        x[c1, s1] + x[c2, s2] <= 1,
                        f"Prerequisite_{c1}_for_{c2}_in_Semester_{s2}_{s1}",
                    )

# corequisite constraints
# if c2 requires c1, then the semester of c2 must be the same or after the semester of c1
for c2 in courses:
    for c1 in corequisites[c2]:
        if has_credit[c1]:
            continue
        for s1 in semesters:
            for s2 in semesters:
                if s2 < s1:
                    prob += (
                        x[c1, s1] + x[c2, s2] <= 1,
                        f"Corequisite_{c1}_for_{c2}_in_Semester_{s2}_{s1}",
                    )

# semester load constraints
# the total number of units taken in each semester must be between min_units and max_units
for s in semesters:
    prob += (
        pulp.lpSum(x[c, s] * units[c] for c in courses) <= max_units,
        f"Max_Units_in_Semester_{s}",
    )
    prob += (
        pulp.lpSum(x[c, s] * units[c] for c in courses) >= min_units,
        f"Min_Units_in_Semester_{s}",
    )

solver = pulp.PULP_CBC_CMD(msg=True, timeLimit=60)
result = prob.solve(solver)

# print the results
if result == pulp.LpStatusOptimal:
    print("Optimal solution found:")
    for s in semesters:
        print(f"Semester {s}:")
        semester_units = 0
        for c in courses:
            if x[c, s].value() == 1:
                gened = " [GenEd]" if is_mcs_gened[c] else ""
                first_year = " [First Year]" if is_first_year[c] else ""
                forced = (
                    f" [Forced Semester #{force_semester[c]}]" if force_semester[c] != 0 else ""
                )
                print(f"{c} - {course_names[c]} ({units[c]}){gened}{first_year}{forced}")
                semester_units += units[c]
        print(f"Total units: {semester_units}")
        print()

else:
    print("No optimal solution found.")
    print(f"Status: {pulp.LpStatus[result]}")
