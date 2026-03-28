# CMU Courses Prerequisites and Corequisites Graph

This diagram shows the relationships between CMU courses:
- **Solid arrows (→)**: Prerequisites (must be taken before)  
- **Dashed arrows (⇢)**: Corequisites (must be taken together or before)
- **Colors**: Each department prefix has a different color

```mermaid
graph TD
    %% Course nodes
    03-125["03-125"]
    05-318["05-318"]
    10-315["10-315"]
    11-442["11-442"]
    15-112["15-112"]
    15-122["15-122"]
    15-150["15-150"]
    15-210["15-210"]
    15-213["15-213"]
    15-251["15-251"]
    15-281["15-281"]
    15-386["15-386"]
    21-120["21-120"]
    21-122["21-122"]
    21-128["21-128"]
    21-201["21-201"]
    21-241["21-241"]
    21-259["21-259"]
    21-260["21-260"]
    21-270["21-270"]
    21-292["21-292"]
    21-295["21-295"]
    21-369["21-369"]
    21-393["21-393"]
    33-121["33-121"]
    36-200["36-200"]
    36-218["36-218"]
    36-226["36-226"]
    36-401["36-401"]
    36-402["36-402"]
    36-410["36-410"]
    38-101["38-101"]
    38-110["38-110"]
    38-220["38-220"]
    38-230["38-230"]
    38-330["38-330"]
    38-430["38-430"]
    70-122["70-122"]
    73-102["73-102"]
    73-103["73-103"]
    73-240["73-240"]
    76-107["76-107"]
    80-180["80-180"]
    80-249["80-249"]
    85-213["85-213"]
    99-101["99-101"]

    %% Class assignments for departments
    class 03-125 bio
    class 05-318 hai
    class 10-315 ml
    class 11-442 se
    class 15-112,15-122,15-150,15-210,15-213,15-251,15-281,15-386 cs
    class 21-120,21-122,21-128,21-201,21-241,21-259,21-260,21-270,21-292,21-295,21-369,21-393 math
    class 33-121 physics
    class 36-200,36-218,36-226,36-401,36-402,36-410 stats
    class 38-101,38-110,38-220,38-230,38-330,38-430 engage
    class 70-122 business
    class 73-102,73-103,73-240 econ
    class 76-107 writing
    class 80-180,80-249 language
    class 85-213 hci
    class 99-101 core

    %% Department color definitions
    classDef bio fill:#e1f5fe,stroke:#01579b,stroke-width:2px,color:#000000
    classDef hai fill:#f3e5f5,stroke:#4a148c,stroke-width:2px,color:#000000
    classDef ml fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px,color:#000000
    classDef se fill:#fff3e0,stroke:#e65100,stroke-width:2px,color:#000000
    classDef cs fill:#e3f2fd,stroke:#0d47a1,stroke-width:2px,color:#000000
    classDef math fill:#fce4ec,stroke:#880e4f,stroke-width:2px,color:#000000
    classDef physics fill:#e0f2f1,stroke:#004d40,stroke-width:2px,color:#000000
    classDef stats fill:#fff8e1,stroke:#f57f17,stroke-width:2px,color:#000000
    classDef engage fill:#f1f8e9,stroke:#33691e,stroke-width:2px,color:#000000
    classDef business fill:#fafafa,stroke:#424242,stroke-width:2px,color:#000000
    classDef econ fill:#e8eaf6,stroke:#283593,stroke-width:2px,color:#000000
    classDef writing fill:#fcf4ff,stroke:#6a1b9a,stroke-width:2px,color:#000000
    classDef language fill:#e0f7fa,stroke:#00695c,stroke-width:2px,color:#000000
    classDef hci fill:#fff1f0,stroke:#d84315,stroke-width:2px,color:#000000
    classDef core fill:#f9fbe7,stroke:#827717,stroke-width:2px,color:#000000

    %% Prerequisites (solid arrows)
    15-112 --> 15-122
    21-128 --> 15-122
    15-112 --> 15-150
    21-128 --> 15-150
    15-122 --> 15-210
    15-150 --> 15-210
    15-122 --> 15-213
    15-122 --> 15-251
    21-128 --> 15-251
    15-122 --> 15-281
    21-241 --> 15-281
    21-128 --> 15-281
    15-122 --> 15-386
    21-122 --> 15-386
    21-122 --> 21-259
    21-122 --> 21-260
    21-120 --> 21-270
    21-122 --> 21-292
    21-241 --> 21-292
    15-251 --> 21-292
    15-251 --> 21-393
    21-292 --> 21-393
    15-112 --> 21-369
    21-259 --> 21-369
    21-241 --> 21-369
    21-260 --> 21-369
    21-120 --> 33-121
    21-120 --> 36-218
    36-218 --> 36-226
    36-218 --> 36-401
    21-241 --> 36-401
    36-401 --> 36-402
    36-218 --> 36-410
    73-102 --> 73-103
    73-102 --> 73-240
    73-103 --> 73-240
    21-259 --> 73-240
    15-122 --> 85-213
    15-122 --> 10-315
    21-128 --> 10-315
    36-218 --> 10-315
    21-241 --> 10-315
    36-218 --> 11-442
    15-210 --> 11-442
    15-213 --> 11-442
    21-241 --> 11-442

    %% Corequisites (dashed arrows)
    15-122 -.-> 15-112
    21-128 -.-> 15-112
    21-128 -.-> 21-120
    33-121 -.-> 21-120
    21-259 -.-> 21-122
    15-281 -.-> 21-122
``` 