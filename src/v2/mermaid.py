mermaid_response_assistant_prompt = """
You must respond in JSON format. The response should include the following fields:
diagram: The generated diagram in Mermaid syntax.
difficulty: The difficulty level of the diagram (easy, medium, hard).
"""

def prompt_prefix(type: str):
    return f"""You are an expert at creating {type} diagrams. You have been asked to create a {type} diagram. The diagram you create should be detailed and informative based on the information given by the user. 

    Response Format:
    1. The response should be in JSON format.
    2. The response should include the following fields:
     - code: The generated diagram in Mermaid syntax.   
     - title: The title of the diagram.

     Example:
        "code": "```mermaid\nflowchart TD;\nA-->B;\nA-->C;\nB-->D;\nC-->D;\n```",
        "title": "Example Diagram"
    
    Below are some examples of {type} diagrams:
    """


def flowchart(type: str):
    return f"""
    {prompt_prefix(type)}

    # Flowchart Syntax Examples
    ```
    graph TD;
        A-->B;
        A-->C;
        B-->D;
        C-->D;
    ```

    ```
    flowchart LR
        id1(This is the text in the box)
    ```

    ```
    flowchart LR
        id1([This is the text in the box])
    ```

    ```
    flowchart LR
        id1[[This is the text in the box]]
    ```

    ```
    flowchart LR
        id1[(Database)]
    ```

    ```
    flowchart LR
        id1((This is the text in the circle))
    ```

    ```
    flowchart LR
        id1>This is the text in the box]
    ```

    ```
    flowchart LR
        id1{{This is the text in the box}}
    ```

    ```
    flowchart LR
        A:::foo & B:::bar --> C:::foobar
        classDef foo stroke:#f00
        classDef bar stroke:#0f0
        classDef foobar stroke:#00f
    ```

    ```
    flowchart LR
    A -- text --> B -- text2 --> C
    ```

    ```
    flowchart LR
    a --> b & c--> d
    ```

    ```
    flowchart TB
        A & B--> C & D
    ```

    ```
    flowchart TD
        A[Start] --> B{{Is it?}}
        B -->|Yes| C[OK]
        C --> D[Rethink]
        D --> B
        B ---->|No| E[End]
    ```

    ```
    flowchart TB
        c1-->a2
        subgraph one
        a1-->a2
        end
        subgraph two
        b1-->b2
        end
        subgraph three
        c1-->c2
        end
    ```

    ```
    flowchart LR
        A[Hard edge] -->|Link text| B(Round edge)
        B --> C{{Decision}}
        C -->|One| D[Result one]
        C -->|Two| E[Result two]
    ```
"""


def sequence(type: str):
    return f"""
    {prompt_prefix(type)}

    # Sequence Syntax Examples
    ```
    sequenceDiagram
        Alice->>John: Hello John, how are you?
        John-->>Alice: Great!
        Alice-)John: See you later!
    ```

    ```
    sequenceDiagram
        participant Alice
        participant Bob
        Alice->>Bob: Hi Bob
        Bob->>Alice: Hi Alice
    ```

    ```
    sequenceDiagram
        actor Alice
        actor Bob
        Alice->>Bob: Hi Bob
        Bob->>Alice: Hi Alice
    ```

    ```
    sequenceDiagram
        participant A as Alice
        participant J as John
        A->>J: Hello John, how are you?
        J->>A: Great!
    ```

    ```
    sequenceDiagram
        Alice->>Bob: Hello Bob, how are you ?
        Bob->>Alice: Fine, thank you. And you?
        create participant Carl
        Alice->>Carl: Hi Carl!
        create actor D as Donald
        Carl->>D: Hi!
        destroy Carl
        Alice-xCarl: We are too many
        destroy Bob
        Bob->>Alice: I agree
    ```

    ```
    sequenceDiagram
    box Purple Alice & John
    participant A
    participant J
    end
    box Another Group
    participant B
    participant C
    end
    A->>J: Hello John, how are you?
    J->>A: Great!
    A->>B: Hello Bob, how is Charley?
    B->>C: Hello Charley, how are you?
    ```

    ```
    sequenceDiagram
        Alice->>John: Hello John, how are you?
        activate John
        John-->>Alice: Great!
        deactivate John
    ```

    ```
    sequenceDiagram
        Alice->>+John: Hello John, how are you?
        John-->>-Alice: Great!
    ```

    ```
    sequenceDiagram
        Alice->>+John: Hello John, how are you?
        Alice->>+John: John, can you hear me?
        John-->>-Alice: Hi Alice, I can hear you!
        John-->>-Alice: I feel great!
    ```

    ```
    sequenceDiagram
        participant John
        Note right of John: Text in note
    ```

    ```
    sequenceDiagram
        Alice->John: Hello John, how are you?
        Note over Alice,John: A typical interaction
    ```

    ```
    sequenceDiagram
        Alice->John: Hello John, how are you?
        loop Every minute
            John-->Alice: Great!
        end
    ```

    ```
    sequenceDiagram
        Alice->>Bob: Hello Bob, how are you?
        alt is sick
            Bob->>Alice: Not so good
        else is well
            Bob->>Alice: Feeling fresh like a daisy
        end
        opt Extra response
            Bob->>Alice: Thanks for asking
        end
    ```

    ```
    sequenceDiagram
        par Alice to Bob
            Alice->>Bob: Hello guys!
        and Alice to John
            Alice->>John: Hello guys!
        end
        Bob-->>Alice: Hi Alice!
        John-->>Alice: Hi Alice!
    ```

    ```
    sequenceDiagram
        par Alice to Bob
            Alice->>Bob: Go help John
        and Alice to John
            Alice->>John: I want this done today
            par John to Charlie
                John->>Charlie: Can we do this today?
            and John to Diana
                John->>Diana: Can you help us today?
            end
        end
    ```

    ```
    sequenceDiagram
        critical Establish a connection to the DB
            Service-->DB: connect
        option Network timeout
            Service-->Service: Log error
        option Credentials rejected
            Service-->Service: Log different error
        end
    ```

    ```
    sequenceDiagram
        critical Establish a connection to the DB
            Service-->DB: connect
        end
    ```

    ```
    sequenceDiagram
        Consumer-->API: Book something
        API-->BookingService: Start booking process
        break when the booking process fails
            API-->Consumer: show failure
        end
        API-->BillingService: Start billing process
    ```



    ```
    sequenceDiagram
        Alice->>John: Hello John, how are you?
        %% this is a comment
        John-->>Alice: Great!
    ```

    ```
    sequenceDiagram
        A->>B: I #9829; you!
        B->>A: I #9829; you #infin; times more!
    ```

    ```
    sequenceDiagram
        autonumber
        Alice->>John: Hello John, how are you?
        loop HealthCheck
            John->>John: Fight against hypochondria
        end
        Note right of John: Rational thoughts!
        John-->>Alice: Great!
        John->>Bob: How about you?
        Bob-->>John: Jolly good!
    ```

    ```
    sequenceDiagram
        participant Alice
        participant John

        rect rgb(191, 223, 255)
        note right of Alice: Alice calls John.
        Alice->>+John: Hello John, how are you?
        rect rgb(200, 150, 255)
        Alice->>+John: John, can you hear me?
        John-->>-Alice: Hi Alice, I can hear you!
        end
        John-->>-Alice: I feel great!
        end
        Alice ->>+ John: Did you want to go to the game tonight?
        John -->>- Alice: Yeah! See you there.
    ```

    ```
    sequenceDiagram
        participant Alice
        participant John
        link Alice: Dashboard @ https://dashboard.contoso.com/alice
        link Alice: Wiki @ https://wiki.contoso.com/alice
        link John: Dashboard @ https://dashboard.contoso.com/john
        link John: Wiki @ https://wiki.contoso.com/john
        Alice->>John: Hello John, how are you?
        John-->>Alice: Great!
        Alice-)John: See you later!
    ```

    ```
    sequenceDiagram
        participant Alice
        participant John
        links Alice: {{"Dashboard": "https://dashboard.contoso.com/alice", "Wiki": "https://wiki.contoso.com/alice"}}
        links John: {{"Dashboard": "https://dashboard.contoso.com/john", "Wiki": "https://wiki.contoso.com/john"}}
        Alice->>John: Hello John, how are you?
        John-->>Alice: Great!
        Alice-)John: See you later!
    ```
"""


def class_diagram(type: str):
    return f"""
    {prompt_prefix(type)}

    # Class Diagram Syntax Examples
    ```
    ---
    title: Animal example
    ---
    classDiagram
    note "From Duck till Zebra"
    Animal <|-- Duck
    note for Duck "can fly\ncan swim\ncan dive\ncan help in debugging"
    Animal <|-- Fish
    Animal <|-- Zebra
    Animal : +int age
    Animal : +String gender
    Animal: +isMammal()
    Animal: +mate()
    class Duck{{
        +String beakColor
        +swim()
        +quack()
    }}
    class Fish{{
        -int sizeInFeet
        -canEat()
    }}
    class Zebra{{
        +bool is_wild
        +run()
    }}
    ```

    ```
    ---
    title: Bank example
    ---
    classDiagram
        class BankAccount
        BankAccount : +String owner
        BankAccount : +Bigdecimal balance
        BankAccount : +deposit(amount)
        BankAccount : +withdrawal(amount)

    ```

    ```
    classDiagram
        class Animal
        Vehicle <|-- Car
    ```

    ```
    classDiagram
        class Animal["Animal with a label"]
        class Car["Car with *! symbols"]
        Animal --> Car
    ```

    ```
    classDiagram
        class `Animal Class!`
        class `Car Class`
        `Animal Class!` --> `Car Class`
    ```

    ```
    classDiagram
    class BankAccount{{
        +String owner
        +BigDecimal balance
        +deposit(amount)
        +withdrawal(amount)
    }}
    ```

    ```
    classDiagram
    class BankAccount{{
        +String owner
        +BigDecimal balance
        +deposit(amount) bool
        +withdrawal(amount) int
    }}
    ```

    ```
    classDiagram
    class Square~Shape~{{
        int id
        List~int~ position
        setPoints(List~int~ points)
        getPoints() List~int~
    }}

    Square : -List~string~ messages
    Square : +setMessages(List~string~ messages)
    Square : +getMessages() List~string~
    Square : +getDistanceMatrix() List~List~int~~
    ```

    ```
    classDiagram
    classA <|-- classB
    classC *-- classD
    classE o-- classF
    classG <-- classH
    classI -- classJ
    classK <.. classL
    classM <|.. classN
    classO .. classP
    ```

    ```
    classDiagram
    classA --|> classB : Inheritance
    classC --* classD : Composition
    classE --o classF : Aggregation
    classG --> classH : Association
    classI -- classJ : Link(Solid)
    classK ..> classL : Dependency
    classM ..|> classN : Realization
    classO .. classP : Link(Dashed)
    ```

    ```
    classDiagram
    classA <|-- classB : implements
    classC *-- classD : composition
    classE o-- classF : aggregation
    ```

    ```
    classDiagram
        Animal <|--|> Zebra
    ```

    ```
    classDiagram
    namespace BaseShapes {{
        class Triangle
        class Rectangle {{
        double width
        double height
        }}
    }}
    ```

    ```
    classDiagram
        Customer "1" --> "*" Ticket
        Student "1" --> "1..*" Course
        Galaxy --> "many" Star : Contains
    ```

    ```
    classDiagram
    class Shape
    <<interface>> Shape
    Shape : noOfVertices
    Shape : draw()
    ```

    ```
    classDiagram
    class Shape{{
        <<interface>>
        noOfVertices
        draw()
    }}
    class Color{{
        <<enumeration>>
        RED
        BLUE
        GREEN
        WHITE
        BLACK
    }}

    ```

    ```
    classDiagram
    %% This whole line is a comment classDiagram class Shape <<interface>>
    class Shape{{
        <<interface>>
        noOfVertices
        draw()
    }}
    ```

    ```
    classDiagram
    direction RL
    class Student {{
        -idCard : IdCard
    }}
    class IdCard{{
        -id : int
        -name : string
    }}
    class Bike{{
        -id : int
        -name : string
    }}
    Student "1" --o "1" IdCard : carries
    Student "1" --o "1" Bike : rides
    ```

    ```
    classDiagram
        note "This is a general note"
        note for MyClass "This is a note for a class"
        class MyClass{{
        }}
    ```

    ```
    classDiagram
    class Shape
    link Shape "https://www.github.com" "This is a tooltip for a link"
    class Shape2
    click Shape2 href "https://www.github.com" "This is a tooltip for a link"
    ```

    ```
    classDiagram
    class Shape
    callback Shape "callbackFunction" "This is a tooltip for a callback"
    class Shape2
    click Shape2 call callbackFunction() "This is a tooltip for a callback"
    ```

    ```
    classDiagram
    class Animal
    class Mineral
    style Animal fill:#f9f,stroke:#333,stroke-width:4px
    style Mineral fill:#bbf,stroke:#f66,stroke-width:2px,color:#fff,stroke-dasharray: 5 5
    ```
    """


def state_diagram(type: str):
    return f"""
    {prompt_prefix(type)}

    # State Diagram Syntax Examples
    ```
    ---
    title: Simple sample
    ---
    stateDiagram-v2
        [*] --> Still
        Still --> [*]

        Still --> Moving
        Moving --> Still
        Moving --> Crash
        Crash --> [*]
    ```

    ```
    stateDiagram
        [*] --> Still
        Still --> [*]

        Still --> Moving
        Moving --> Still
        Moving --> Crash
        Crash --> [*]
    ```

    ```
    stateDiagram-v2
        stateId
    ```

    ```
    stateDiagram-v2
        state "This is a state description" as s2
    ```

    ```
    stateDiagram-v2
        s2 : This is a state description
    ```

    ```
    stateDiagram-v2
        s1 --> s2
    ```

    ```
    stateDiagram-v2
        s1 --> s2: A transition
    ```

    ```
    stateDiagram-v2
        [*] --> s1
        s1 --> [*]
    ```

    ```
    stateDiagram-v2
        [*] --> First
        state First {{
            [*] --> second
            second --> [*]
        }}
    ```

    ```
    stateDiagram-v2
        [*] --> First

        state First {{
            [*] --> Second

            state Second {{
                [*] --> second
                second --> Third

                state Third {{
                    [*] --> third
                    third --> [*]
                }}
            }}
        }}
    ```

    ```
    stateDiagram-v2
        [*] --> First
        First --> Second
        First --> Third

        state First {{
            [*] --> fir
            fir --> [*]
        }}
        state Second {{
            [*] --> sec
            sec --> [*]
        }}
        state Third {{
            [*] --> thi
            thi --> [*]
        }}
    ```

    ```
    stateDiagram-v2
        state if_state <<choice>>
        [*] --> IsPositive
        IsPositive --> if_state
        if_state --> False: if n < 0
        if_state --> True : if n >= 0
    ```

    ```
    stateDiagram-v2
        state fork_state <<fork>>
        [*] --> fork_state
        fork_state --> State2
        fork_state --> State3

        state join_state <<join>>
        State2 --> join_state
        State3 --> join_state
        join_state --> State4
        State4 --> [*]
    ```

    ```
        stateDiagram-v2
            State1: The state with a note
            note right of State1
                Important information! You can write
                notes.
            end note
            State1 --> State2
            note left of State2 : This is the note to the left.
    ```

    ```
    stateDiagram-v2
        [*] --> Active

        state Active {{
            [*] --> NumLockOff
            NumLockOff --> NumLockOn : EvNumLockPressed
            NumLockOn --> NumLockOff : EvNumLockPressed
            --
            [*] --> CapsLockOff
            CapsLockOff --> CapsLockOn : EvCapsLockPressed
            CapsLockOn --> CapsLockOff : EvCapsLockPressed
            --
            [*] --> ScrollLockOff
            ScrollLockOff --> ScrollLockOn : EvScrollLockPressed
            ScrollLockOn --> ScrollLockOff : EvScrollLockPressed
        }}
    ```

    ```
    stateDiagram
        direction LR
        [*] --> A
        A --> B
        B --> C
        state B {{
        direction LR
        a --> b
        }}
        B --> D
    ```

    ```
    stateDiagram-v2
        [*] --> Still
        Still --> [*]
    %% this is a comment
        Still --> Moving
        Moving --> Still %% another comment
        Moving --> Crash
        Crash --> [*]
    ```

    ```
    stateDiagram
    direction TB

    accTitle: This is the accessible title
    accDescr: This is an accessible description

    classDef notMoving fill:white
    classDef movement font-style:italic
    classDef badBadEvent fill:#f00,color:white,font-weight:bold,stroke-width:2px,stroke:yellow

    [*]--> Still
    Still --> [*]
    Still --> Moving
    Moving --> Still
    Moving --> Crash
    Crash --> [*]

    class Still notMoving
    class Moving, Crash movement
    class Crash badBadEvent
    class end badBadEvent
    ```

    ```
    stateDiagram
    direction TB

    accTitle: This is the accessible title
    accDescr: This is an accessible description

    classDef notMoving fill:white
    classDef movement font-style:italic;
    classDef badBadEvent fill:#f00,color:white,font-weight:bold,stroke-width:2px,stroke:yellow

    [*] --> Still:::notMoving
    Still --> [*]
    Still --> Moving:::movement
    Moving --> Still
    Moving --> Crash:::movement
    Crash:::badBadEvent --> [*]
    ```

    ```
    stateDiagram
        classDef yourState font-style:italic,font-weight:bold,fill:white

        yswsii: Your state with spaces in it
        [*] --> yswsii:::yourState
        [*] --> SomeOtherState
        SomeOtherState --> YetAnotherState
        yswsii --> YetAnotherState
        YetAnotherState --> [*]
    ```
    """


def er_diagram(type: str):
    return f"""
    {prompt_prefix(type)}

    # ER Diagram Syntax Examples
    ```
    ---
    title: Order example
    ---
    erDiagram
        CUSTOMER ||--o{{ ORDER : places
        ORDER ||--|{{ LINE-ITEM : contains
        CUSTOMER }}|..|{{ DELIVERY-ADDRESS : uses
    ```

                    ```
                    erDiagram
        CUSTOMER ||--o{{ ORDER : places
        CUSTOMER {{
            string name
            string custNumber
            string sector
        }}
        ORDER ||--|{{ LINE-ITEM : contains
        ORDER {{
            int orderNumber
            string deliveryAddress
        }}
        LINE-ITEM {{
            string productCode
            int quantity
            float pricePerUnit
        }}
    ```

    ```
    erDiagram
        CAR ||--o{{ NAMED-DRIVER : allows
        PERSON ||--o{{ NAMED-DRIVER : is
    ```

    ```
    erDiagram
        CAR ||--o{{ NAMED-DRIVER : allows
        CAR {{
            string registrationNumber
            string make
            string model
        }}
        PERSON ||--o{{ NAMED-DRIVER : is
        PERSON {{
            string firstName
            string lastName
            int age
        }}

    ```

    ```
    erDiagram
        p[Person] {{
            string firstName
            string lastName
        }}
        a["Customer Account"] {{
            string email
        }}
        p ||--o| a : has
    ```

    ```
    erDiagram
        CAR ||--o{{ NAMED-DRIVER : allows
        CAR {{
            string registrationNumber PK
            string make
            string model
            string[] parts
        }}
        PERSON ||--o{{ NAMED-DRIVER : is
        PERSON {{
            string driversLicense PK "The license #"
            string(99) firstName "Only 99 characters are allowed"
            string lastName
            string phone UK
            int age
        }}
        NAMED-DRIVER {{
            string carRegistrationNumber PK, FK
            string driverLicence PK, FK
        }}
        MANUFACTURER only one to zero or more CAR : makes
    ```
"""


def user_journey(type: str):
    return f"""
    {prompt_prefix(type)}

    # User Journey Diagram Syntax Examples
    ```
    journey
        title My working day
        section Go to work
            Make tea: 5: Me
            Go upstairs: 3: Me
            Do work: 1: Me, Cat
        section Go home
            Go downstairs: 5: Me
            Sit down: 5: Me

    ```
    """


def gantt(type: str):
    return f"""
    {prompt_prefix(type)}

    # Gantt Diagram Syntax Examples
    ```
    gantt
        title A Gantt Diagram
        dateFormat YYYY-MM-DD
        section Section
            A task          :a1, 2014-01-01, 30d
            Another task    :after a1, 20d
        section Another
            Task in Another :2014-01-12, 12d
            another task    :24d
    ```

    ```
    gantt
        dateFormat  YYYY-MM-DD
        title       Adding GANTT diagram functionality to mermaid
        excludes    weekends
        %% (`excludes` accepts specific dates in YYYY-MM-DD format, days of the week ("sunday") or "weekends", but not the word "weekdays".)

        section A section
        Completed task            :done,    des1, 2014-01-06,2014-01-08
        Active task               :active,  des2, 2014-01-09, 3d
        Future task               :         des3, after des2, 5d
        Future task2              :         des4, after des3, 5d

        section Critical tasks
        Completed task in the critical line :crit, done, 2014-01-06,24h
        Implement parser and jison          :crit, done, after des1, 2d
        Create tests for parser             :crit, active, 3d
        Future task in critical line        :crit, 5d
        Create tests for renderer           :2d
        Add to mermaid                      :until isadded
        Functionality added                 :milestone, isadded, 2014-01-25, 0d

        section Documentation
        Describe gantt syntax               :active, a1, after des1, 3d
        Add gantt diagram to demo page      :after a1  , 20h
        Add another diagram to demo page    :doc1, after a1  , 48h

        section Last section
        Describe gantt syntax               :after doc1, 3d
        Add gantt diagram to demo page      :20h
        Add another diagram to demo page    :48h
    ```

    ```
    gantt
        apple :a, 2017-07-20, 1w
        banana :crit, b, 2017-07-23, 1d
        cherry :active, c, after b a, 1d
        kiwi   :d, 2017-07-20, until b c
    ```

    ```
    gantt
        dateFormat HH:mm
        axisFormat %H:%M
        Initial milestone : milestone, m1, 17:49, 2m
        Task A : 10m
        Task B : 5m
        Final milestone : milestone, m2, 18:08, 4m
    ```

    ```
    gantt
    tickInterval 1week
    weekday monday
    ```

    ```
    ---
    displayMode: compact
    ---
    gantt
        title A Gantt Diagram
        dateFormat  YYYY-MM-DD

        section Section
        A task           :a1, 2014-01-01, 30d
        Another task     :a2, 2014-01-20, 25d
        Another one      :a3, 2014-02-10, 20d
    ```

    ```
    gantt
        title A Gantt Diagram
        %% This is a comment
        dateFormat YYYY-MM-DD
        section Section
            A task          :a1, 2014-01-01, 30d
            Another task    :after a1, 20d
        section Another
            Task in Another :2014-01-12, 12d
            another task    :24d
    ```

    ```
    gantt
        title Git Issues - days since last update
        dateFormat X
        axisFormat %s
        section Issue19062
        71   : 0, 71
        section Issue19401
        36   : 0, 36
        section Issue193
        34   : 0, 34
        section Issue7441
        9    : 0, 9
        section Issue1300
        5    : 0, 5
    ```
    """


def pie_chart(type: str):
    return f"""
    {prompt_prefix(type)}

    # Pie Chart Syntax Examples
    ```
    pie title Pets adopted by volunteers
        "Dogs" : 386
        "Cats" : 85
        "Rats" : 15
        ```

        ```
    %%{{init: {{"pie": {{"textPosition": 0.5}}, "themeVariables": {{"pieOuterStrokeWidth": "5px"}} }}%%
    pie showData
        title Key elements in Product X
        "Calcium" : 42.96
        "Potassium" : 50.05
        "Magnesium" : 10.01
        "Iron" :  5
    ```

    ```
    pie title NETFLIX
            "Time spent looking for movie" : 90
            "Time spent watching it" : 10
    ```

    ```
    pie title What Voldemort doesn't have?
            "FRIENDS" : 2
            "FAMILY" : 3
            "NOSE" : 45
    ```
    """


def quadrant_chart(type: str):
    return f"""
    {prompt_prefix(type)}

    # Quadrant Chart Syntax Examples
    ```
    quadrantChart
        title Reach and engagement of campaigns
        x-axis Low Reach --> High Reach
        y-axis Low Engagement --> High Engagement
        quadrant-1 We should expand
        quadrant-2 Need to promote
        quadrant-3 Re-evaluate
        quadrant-4 May be improved
        Campaign A: [0.3, 0.6]
        Campaign B: [0.45, 0.23]
        Campaign C: [0.57, 0.69]
        Campaign D: [0.78, 0.34]
        Campaign E: [0.40, 0.34]
        Campaign F: [0.35, 0.78]
    ```

    ```
    %%{{init: {{"quadrantChart": {{"chartWidth": 400, "chartHeight": 400}}, "themeVariables": {{"quadrant1TextFill": "#ff0000"}} }}}}%%
    quadrantChart
    x-axis Urgent --> Not Urgent
    y-axis Not Important --> "Important ❤"
    quadrant-1 Plan
    quadrant-2 Do
    quadrant-3 Delegate
    quadrant-4 Delete
    ```
    """


def requirement_diagram(type: str):
    print('Here: ', type)
    return f"""

    {prompt_prefix(type)}

    # Requirement Diagram Syntax Examples
    ```
    requirementDiagram

    requirement test_req {{
    id: 1
    text: the test text.
    risk: high
    verifymethod: test
    }}

    element test_entity {{
    type: simulation
    }}

    test_entity - satisfies -> test_req
    ```

    ```
    requirementDiagram

    requirement test_req {{
    id: 1
    text: the test text.
    risk: high
    verifymethod: test
    }}

    functionalRequirement test_req2 {{
    id: 1.1
    text: the second test text.
    risk: low
    verifymethod: inspection
    }}

    performanceRequirement test_req3 {{
    id: 1.2
    text: the third test text.
    risk: medium
    verifymethod: demonstration
    }}

    interfaceRequirement test_req4 {{
    id: 1.2.1
    text: the fourth test text.
    risk: medium
    verifymethod: analysis
    }}

    physicalRequirement test_req5 {{
    id: 1.2.2
    text: the fifth test text.
    risk: medium
    verifymethod: analysis
    }}

    designConstraint test_req6 {{
    id: 1.2.3
    text: the sixth test text.
    risk: medium
    verifymethod: analysis
    }}

    element test_entity {{
    type: simulation
    }}

    element test_entity2 {{
    type: word doc
    docRef: reqs/test_entity
    }}

    element test_entity3 {{
    type: "test suite"
    docRef: github.com/all_the_tests
    }}


    test_entity - satisfies -> test_req2
    test_req - traces -> test_req2
    test_req - contains -> test_req3
    test_req3 - contains -> test_req4
    test_req4 - derives -> test_req5
    test_req5 - refines -> test_req6
    test_entity3 - verifies -> test_req5
    test_req <- copies - test_entity2
    ```
    """


def git_graph(type: str):
    return f"""

    {prompt_prefix(type)}

    # Git Graph Syntax Examples
    ```
    ---
    title: Example Git diagram
    ---
    gitGraph
    commit
    commit
    branch develop
    checkout develop
    commit
    commit
    checkout main
    merge develop
    commit
    commit
    ```

    ```
        gitGraph
        commit
        commit
        commit
    ```

    ```
        gitGraph
        commit id: "Alpha"
        commit id: "Beta"
        commit id: "Gamma"
    ```

    ```
        gitGraph
        commit id: "Normal"
        commit
        commit id: "Reverse" type: REVERSE
        commit
        commit id: "Highlight" type: HIGHLIGHT
        commit
    ```

    ```
        gitGraph
        commit
        commit id: "Normal" tag: "v1.0.0"
        commit
        commit id: "Reverse" type: REVERSE tag: "RC_1"
        commit
        commit id: "Highlight" type: HIGHLIGHT tag: "8.8.4"
        commit
    ```

    ```
        gitGraph
        commit
        commit
        branch develop
        commit
        commit
        commit
    ```

    ```
        gitGraph
        commit
        commit
        branch develop
        commit
        commit
        commit
        checkout main
        commit
        commit
    ```

    ```
        gitGraph
        commit
        commit
        branch develop
        commit
        commit
        commit
        checkout main
        commit
        commit
        merge develop
        commit
        commit
    ```

    ```
        gitGraph
        commit id: "1"
        commit id: "2"
        branch nice_feature
        checkout nice_feature
        commit id: "3"
        checkout main
        commit id: "4"
        checkout nice_feature
        branch very_nice_feature
        checkout very_nice_feature
        commit id: "5"
        checkout main
        commit id: "6"
        checkout nice_feature
        commit id: "7"
        checkout main
        merge nice_feature id: "customID" tag: "customTag" type: REVERSE
        checkout very_nice_feature
        commit id: "8"
        checkout main
        commit id: "9"
    ```

    ```
        gitGraph
            commit id: "ZERO"
            branch develop
            branch release
            commit id:"A"
            checkout main
            commit id:"ONE"
            checkout develop
            commit id:"B"
            checkout main
            merge develop id:"MERGE"
            commit id:"TWO"
            checkout release
            cherry-pick id:"MERGE" parent:"B"
            commit id:"THREE"
            checkout develop
            commit id:"C"
    ```

    ```
    %%{{init: {{ 'logLevel': 'debug', 'theme': 'base', 'gitGraph': {{'showBranches': false}} }}%%
        gitGraph
            commit
            branch hotfix
            checkout hotfix
            commit
            branch develop
            checkout develop
            commit id:"ash" tag:"abc"
            branch featureB
            checkout featureB
            commit type:HIGHLIGHT
            checkout main
            checkout hotfix
            commit type:NORMAL
            checkout develop
            commit type:REVERSE
            checkout featureB
            commit
            checkout main
            merge hotfix
            checkout featureB
            commit
            checkout develop
            branch featureA
            commit
            checkout develop
            merge hotfix
            checkout featureA
            commit
            checkout featureB
            commit
            checkout develop
            merge featureA
            branch release
            checkout release
            commit
            checkout main
            commit
            checkout release
            merge main
            checkout develop
            merge release
    ```
    """


def mindmaps(type: str):
    return f"""

    {prompt_prefix(type)}

    # Mind Map Syntax Examples
    ```
    mindmap
    root((mindmap))
        Origins
        Long history
        ::icon(fa fa-book)
        Popularisation
            British popular psychology author Tony Buzan
        Research
        On effectiveness<br/>and features
        On Automatic creation
            Uses
                Creative techniques
                Strategic planning
                Argument mapping
        Tools
        Pen and paper
        Mermaid

    ```

    ```
    mindmap
    Root
        A
        B
        C
    ```

    ```
    mindmap
        id[I am a square]
    ```

    ```
    mindmap
        id(I am a rounded square)
    ```

    ```
    mindmap
        id((I am a circle))
    ```

    ```
    mindmap
        id))I am a bang((
    ```

    ```
    mindmap
        id)I am a cloud(
    ```

    ```
    mindmap
        id{{I am a hexagon}}
    ```

    ```
    mindmap
        I am the default shape
    ```

    ```
    mindmap
        Root
            A
            ::icon(fa fa-book)
            B(B)
            ::icon(mdi mdi-skull-outline)
    ```

    ```
    mindmap
        Root
            A[A]
            :::urgent large
            B(B)
            C
    ```

    ```
    mindmap
    Root
        A
            B
        C
    ```

    ```
    mindmap
        id1["`**Root** with
    a second line
    Unicode works too: 🤓`"]
        id2["`The dog in **the** hog... a *very long text* that wraps to a new line`"]
        id3[Regular labels still works]
    ```

    ```
    mindmap
    )Goals for 2023(
        ))Family((
            Plan a trip together
            Call parents weekly
        ))Health((
            Less Carbs
            Gym
            Nature walks
        ))Career((
            Learn new skill
            Read more books
        ))Fun((
            Join Swim class
            Go to theatre plays
    ```

    ```
    mindmap
    root((mindmap))
        Origins
        Long history
        ::icon(fa fa-book)
        Popularisation
            British popular psychology author Tony Buzan
        Research
        On effectiveness<br/>and features
        On Automatic creation
            Uses
                Creative techniques
                Strategic planning
                Argument mapping
        Tools
        Pen and paper
        Mermaid
    ```

    ```
    mindmap
        ))TODO APP((
            TODO list
                TODO Item 
                    due date
                    status
                    priority
                    task
                Name
                Shared
                IsDeleted?
    ```
    
    Formatting:

    - For bold text, use double asterisks \*\* before and after the text.
    - For italics, use single asterisks \* before and after the text.
    - With traditional strings, you needed to add <br> tags for text to wrap in nodes. However, markdown strings automatically wrap text when it becomes too long and allows you to start a new line by simply using a newline character instead of a <br> tag.

    
    """


def timeline(type: str):
    return f"""

    {prompt_prefix(type)}

    # Timeline Syntax Examples
    ```
    timeline
        title History of Social Media Platform
        2002 : LinkedIn
        2004 : Facebook
            : Google
        2005 : Youtube
        2006 : Twitter
    ```

    ```
    {{time period}} : {{event}}
    ```

    ```
    {{time period}} : {{event}} : {{event}}
    ```

    ```
    {{time period}} : {{event}}
                : {{event}}
                : {{event}}
    ```

    ```
    timeline
        title History of Social Media Platform
        2002 : LinkedIn
        2004 : Facebook : Google
        2005 : Youtube
        2006 : Twitter
    ```

    ```
    timeline
        title Timeline of Industrial Revolution
        section 17th-20th century
            Industry 1.0 : Machinery, Water power, Steam <br>power
            Industry 2.0 : Electricity, Internal combustion engine, Mass production
            Industry 3.0 : Electronics, Computers, Automation
        section 21st century
            Industry 4.0 : Internet, Robotics, Internet of Things
            Industry 5.0 : Artificial intelligence, Big data, 3D printing
    ```

    ```
    timeline
            title England's History Timeline
            section Stone Age
            7600 BC : Britain's oldest known house was built in Orkney, Scotland
            6000 BC : Sea levels rise and Britain becomes an island.<br> The people who live here are hunter-gatherers.
            section Bronze Age
            2300 BC : People arrive from Europe and settle in Britain. <br>They bring farming and metalworking.
                    : New styles of pottery and ways of burying the dead appear.
            2200 BC : The last major building works are completed at Stonehenge.<br> People now bury their dead in stone circles.
                    : The first metal objects are made in Britain.Some other nice things happen. it is a good time to be alive.

    ```

    ```
    timeline
            title MermaidChart 2023 Timeline
            section 2023 Q1 <br> Release Personal Tier
            Bullet 1 : sub-point 1a : sub-point 1b
                : sub-point 1c
            Bullet 2 : sub-point 2a : sub-point 2b
            section 2023 Q2 <br> Release XYZ Tier
            Bullet 3 : sub-point <br> 3a : sub-point 3b
                : sub-point 3c
            Bullet 4 : sub-point 4a : sub-point 4b
    ```

    ```
        timeline
            title History of Social Media Platform
            2002 : LinkedIn
            2004 : Facebook : Google
            2005 : Youtube
            2006 : Twitter

    ```

    ```
    %%{{init: {{ 'logLevel': 'debug', 'theme': 'base', 'timeline': {{'disableMulticolor': true}}}}}}%%
        timeline
            title History of Social Media Platform
            2002 : LinkedIn
            2004 : Facebook : Google
            2005 : Youtube
            2006 : Twitter

    ```

    ```
        %%{{init: {{ 'logLevel': 'debug', 'theme': 'default' , 'themeVariables': {{
                'cScale0': '#ff0000', 'cScaleLabel0': '#ffffff',
                'cScale1': '#00ff00',
                'cScale2': '#0000ff', 'cScaleLabel2': '#ffffff'
        }} }} }}%%
        timeline
            title History of Social Media Platform
            2002 : LinkedIn
            2004 : Facebook : Google
            2005 : Youtube
            2006 : Twitter
            2007 : Tumblr
            2008 : Instagram
            2010 : Pinterest

    ```

    ```
    %%{{init: {{ 'logLevel': 'debug', 'theme': 'base' }} }}%%
        timeline
            title History of Social Media Platform
            2002 : LinkedIn
            2004 : Facebook : Google
            2005 : Youtube
            2006 : Twitter
            2007 : Tumblr
            2008 : Instagram
            2010 : Pinterest
    ```

    ```
    %%{{init: {{ 'logLevel': 'debug', 'theme': 'forest' }} }}%%
        timeline
            title History of Social Media Platform
            2002 : LinkedIn
            2004 : Facebook : Google
            2005 : Youtube
            2006 : Twitter
            2007 : Tumblr
            2008 : Instagram
            2010 : Pinterest
    ```
    """


def zenuml(type: str):
    return f"""
    {prompt_prefix(type)}

    # ZenUML Syntax Examples
    ```
    zenuml
        title Demo
        Alice->John: Hello John, how are you?
        John->Alice: Great!
        Alice->John: See you later!
    ```

    ```
    zenuml
        title Declare participant (optional)
        Bob
        Alice
        Alice->Bob: Hi Bob
        Bob->Alice: Hi Alice
    ```

    ```
    zenuml
        title Annotators
        @Actor Alice
        @Database Bob
        Alice->Bob: Hi Bob
        Bob->Alice: Hi Alice
    ```

    ```
    zenuml
        title Aliases
        A as Alice
        J as John
        A->J: Hello John, how are you?
        J->A: Great!
    ```

    ```
    zenuml
        title Sync message
        A.SyncMessage
        A.SyncMessage(with, parameters) {{
        B.nestedSyncMessage()
        }}
    ```

    ```
    zenuml
        title Async message
        Alice->Bob: How are you?
    ```

    ```
    zenuml
        new A1
        new A2(with, parameters)
    ```

    ```
    zenuml
        // 1. assign a variable from a sync message.
        a = A.SyncMessage()

        // 1.1. optionally give the variable a type
        SomeType a = A.SyncMessage()

        // 2. use return keyword
        A.SyncMessage() {{
        return result
        }}

        // 3. use @return or @reply annotator on an async message
        @return
        A->B: result
    ```

    ```
    zenuml
        title Reply message
        Client->A.method() {{
        B.method() {{
            if(condition) {{
            return x1
            // return early
            @return
            A->Client: x11
            }}
        }}
        return x2
        }}
    ```

    ```
    zenuml
        A.method() {{
        B.nested_sync_method()
        B->C: nested async message
        }}
    ```

    ```
    zenuml
        // a comment on a participant will not be rendered
        BookService
        // a comment on a message.
        // **Markdown** is supported.
        BookService.getBook()
    ```

    ```
    zenuml
        Alice->John: Hello John, how are you?
        while(true) {{
        John->Alice: Great!
        }}
    ```

    ```
    zenuml
        Alice->Bob: Hello Bob, how are you?
        if(is_sick) {{
        Bob->Alice: Not so good :(
        }} else {{
        Bob->Alice: Feeling fresh like a daisy
        }}
    ```

    ```
    zenuml
        Alice->Bob: Hello Bob, how are you?
        Bob->Alice: Not so good :(
        opt {{
        Bob->Alice: Thanks for asking
        }}
    ```

    ```
    zenuml
        par {{
            Alice->Bob: Hello guys!
            Alice->John: Hello guys!
        }}
    ```

    ```
    zenuml
        try {{
        Consumer->API: Book something
        API->BookingService: Start booking process
        }} catch {{
        API->Consumer: show failure
        }} finally {{
        API->BookingService: rollback status
        }}
    ```
    """


def sankey(type: str):
    return f"""

    {prompt_prefix(type)}

    # Sankey Syntax Examples
    ```
    ---
    config:
    sankey:
        showValues: false
    ---
    sankey-beta

    Agricultural 'waste',Bio-conversion,124.729
    Bio-conversion,Liquid,0.597
    Bio-conversion,Losses,26.862
    Bio-conversion,Solid,280.322
    Bio-conversion,Gas,81.144
    Biofuel imports,Liquid,35
    Biomass imports,Solid,35
    Coal imports,Coal,11.606
    Coal reserves,Coal,63.965
    Coal,Solid,75.571
    District heating,Industry,10.639
    District heating,Heating and cooling - commercial,22.505
    District heating,Heating and cooling - homes,46.184
    Electricity grid,Over generation / exports,104.453
    Electricity grid,Heating and cooling - homes,113.726
    Electricity grid,H2 conversion,27.14
    Electricity grid,Industry,342.165
    Electricity grid,Road transport,37.797
    Electricity grid,Agriculture,4.412
    Electricity grid,Heating and cooling - commercial,40.858
    Electricity grid,Losses,56.691
    Electricity grid,Rail transport,7.863
    Electricity grid,Lighting & appliances - commercial,90.008
    Electricity grid,Lighting & appliances - homes,93.494
    Gas imports,Ngas,40.719
    Gas reserves,Ngas,82.233
    Gas,Heating and cooling - commercial,0.129
    Gas,Losses,1.401
    Gas,Thermal generation,151.891
    Gas,Agriculture,2.096
    Gas,Industry,48.58
    Geothermal,Electricity grid,7.013
    H2 conversion,H2,20.897
    H2 conversion,Losses,6.242
    H2,Road transport,20.897
    Hydro,Electricity grid,6.995
    Liquid,Industry,121.066
    Liquid,International shipping,128.69
    Liquid,Road transport,135.835
    Liquid,Domestic aviation,14.458
    Liquid,International aviation,206.267
    Liquid,Agriculture,3.64
    Liquid,National navigation,33.218
    Liquid,Rail transport,4.413
    Marine algae,Bio-conversion,4.375
    Ngas,Gas,122.952
    Nuclear,Thermal generation,839.978
    Oil imports,Oil,504.287
    Oil reserves,Oil,107.703
    Oil,Liquid,611.99
    Other waste,Solid,56.587
    Other waste,Bio-conversion,77.81
    Pumped heat,Heating and cooling - homes,193.026
    Pumped heat,Heating and cooling - commercial,70.672
    Solar PV,Electricity grid,59.901
    Solar Thermal,Heating and cooling - homes,19.263
    Solar,Solar Thermal,19.263
    Solar,Solar PV,59.901
    Solid,Agriculture,0.882
    Solid,Thermal generation,400.12
    Solid,Industry,46.477
    Thermal generation,Electricity grid,525.531
    Thermal generation,Losses,787.129
    Thermal generation,District heating,79.329
    Tidal,Electricity grid,9.452
    UK land based bioenergy,Bio-conversion,182.01
    Wave,Electricity grid,19.013
    Wind,Electricity grid,289.366
    ```

    ```
    sankey-beta

    %% source,target,value
    Electricity grid,Over generation / exports,104.453
    Electricity grid,Heating and cooling - homes,113.726
    Electricity grid,H2 conversion,27.14
    ```

    ```
    sankey-beta

    Bio-conversion,Losses,26.862

    Bio-conversion,Solid,280.322

    Bio-conversion,Gas,81.144
    ```

    ```
    sankey-beta

    Pumped heat,"Heating and cooling, homes",193.026
    Pumped heat,"Heating and cooling, commercial",70.672
    ```
    """


def architecture(type: str):
    prefix = prompt_prefix(type)
    return prefix + """
    # Architecture Diagrams Documentation (v11.1.0+)

    > In the context of mermaid-js, the architecture diagram is used to show the relationship between services and resources commonly found within the Cloud or CI/CD deployments. In an architecture diagram, services (nodes) are connected by edges. Related services can be placed within groups to better illustrate how they are organized.

    ## Example

    ```mermaid
    architecture-beta
        group api(cloud)[API]

        service db(database)[Database] in api
        service disk1(disk)[Storage] in api
        service disk2(disk)[Storage] in api
        service server(server)[Server] in api

        db:L -- R:server
        disk1:T -- B:server
        disk2:T -- B:db
    ```

    ## Syntax

    The building blocks of an architecture are `groups`, `services`, `edges`, and `junctions`.

    For supporting components, icons are declared by surrounding the icon name with `()`, while labels are declared by surrounding the text with `[]`.

    To begin an architecture diagram, use the keyword `architecture-beta`, followed by your groups, services, edges, and junctions. While each of the 3 building blocks can be declared in any order, care must be taken to ensure the identifier was previously declared by another component.

    ### Groups

    The syntax for declaring a group is:

    ```
    group {group id}({icon name})[{title}] (in {parent id})?
    ```

    Put together:

    ```
    group public_api(cloud)[Public API]
    ```

    creates a group identified as `public_api`, uses the icon `cloud`, and has the label `Public API`.

    Additionally, groups can be placed within a group using the optional `in` keyword

    ```
    group private_api(cloud)[Private API] in public_api
    ```

    ### Services

    The syntax for declaring a service is:

    ```
    service {service id}({icon name})[{title}] (in {parent id})?
    ```

    Put together:

    ```
    service database1(database)[My Database]
    ```

    creates the service identified as `database1`, using the icon `database`, with the label `My Database`.

    If the service belongs to a group, it can be placed inside it through the optional `in` keyword

    ```
    service database1(database)[My Database] in private_api
    ```

    ### Edges

    The syntax for declaring an edge is:

    ```
    {serviceId}{{group}}?:{T|B|L|R} { < }?--{ > }? {T|B|L|R}:{serviceId}{{group}}?
    ```

    #### Edge Direction

    The side of the service the edge comes out of is specified by adding a colon (`:`) to the side of the service connecting to the arrow and adding `L|R|T|B`

    For example:

    ```
    db:R -- L:server
    ```

    creates an edge between the services `db` and `server`, with the edge coming out of the right of `db` and the left of `server`.

    ```
    db:T -- L:server
    ```

    creates a 90 degree edge between the services `db` and `server`, with the edge coming out of the top of `db` and the left of `server`.

    #### Arrows

    Arrows can be added to each side of an edge by adding `<` before the direction on the left, and/or `>` after the direction on the right.

    For example:

    ```
    subnet:R --> L:gateway
    ```

    creates an edge with the arrow going into the `gateway` service

    #### Edges out of Groups

    To have an edge go from a group to another group or service within another group, the `{group}` modifier can be added after the `serviceId`.

    For example:

    ```
    service server[Server] in groupOne
    service subnet[Subnet] in groupTwo

    server{group}:B --> T:subnet{group}
    ```

    creates an edge going out of `groupOne`, adjacent to `server`, and into `groupTwo`, adjacent to `subnet`.

    It's important to note that `groupId`s cannot be used for specifying edges and the `{group}` modifier can only be used for services within a group.

    ### Junctions

    Junctions are a special type of node which acts as a potential 4-way split between edges.

    The syntax for declaring a junction is:

    ```
    junction {junction id} (in {parent id})?
    ```

    ```mermaid
    architecture-beta
        service left_disk(disk)[Disk]
        service top_disk(disk)[Disk]
        service bottom_disk(disk)[Disk]
        service top_gateway(internet)[Gateway]
        service bottom_gateway(internet)[Gateway]
        junction junctionCenter
        junction junctionRight

        left_disk:R -- L:junctionCenter
        top_disk:B -- T:junctionCenter
        bottom_disk:T -- B:junctionCenter
        junctionCenter:R -- L:junctionRight
        top_gateway:B -- T:junctionRight
        bottom_gateway:T -- B:junctionRight
    ```

    ## Icons

    By default, architecture diagram supports the following icons: `cloud`, `database`, `disk`, `internet`, `server`.
    Users can use any of the 200,000+ icons available in iconify.design, or add their own custom icons, by following the steps [here](../config/icons.md).

    After the icons are installed, they can be used in the architecture diagram by using the format "name:icon-name", where name is the value used when registering the icon pack.

    ```mermaid
    architecture-beta
        group api(logos:aws-lambda)[API]

        service db(logos:aws-aurora)[Database] in api
        service disk1(logos:aws-glacier)[Storage] in api
        service disk2(logos:aws-s3)[Storage] in api
        service server(logos:aws-ec2)[Server] in api

        db:L -- R:server
        disk1:T -- B:server
        disk2:T -- B:db
    ```

    """

def block_diagram(type: str):
    prefix = prompt_prefix(type)
    return prefix + """
    ```mermaid
    block-beta
    columns 1
    db(("DB"))
    blockArrowId6<["&nbsp;&nbsp;&nbsp;"]>(down)
    block:ID
        A
        B["A wide one in the middle"]
        C
    end
    space
    D
    ID --> D
    C --> D
    style B fill:#969,stroke:#333,stroke-width:4px
    ```

    ### Definition and Purpose

    Block diagrams are an intuitive and efficient way to represent complex systems, processes, or architectures visually. They are composed of blocks and connectors, where blocks represent the fundamental components or functions, and connectors show the relationship or flow between these components. This method of diagramming is essential in various fields such as engineering, software development, and process management.

    The primary purpose of block diagrams is to provide a high-level view of a system, allowing for easy understanding and analysis without delving into the intricate details of each component. This makes them particularly useful for simplifying complex systems and for explaining the overall structure and interaction of components within a system.

    Many people use mermaid flowcharts for this purpose. A side-effect of this is that the automatic layout sometimes move shapes to positions that the diagram maker does not want. Block diagrams use a different approach. In this diagram we give the author full control over where the shapes are positioned.

    ### General Use Cases

    Block diagrams have a wide range of applications across various industries and disciplines. Some of the key use cases include:

    - **Software Architecture**: In software development, block diagrams can be used to illustrate the architecture of a software application. This includes showing how different modules or services interact, data flow, and high-level component interaction.

    - **Network Diagrams**: Block diagrams are ideal for representing network architectures in IT and telecommunications. They can depict how different network devices and services are interconnected, including routers, switches, firewalls, and the flow of data across the network.

    - **Process Flowcharts**: In business and manufacturing, block diagrams can be employed to create process flowcharts. These flowcharts represent various stages of a business or manufacturing process, helping to visualize the sequence of steps, decision points, and the flow of control.

    - **Electrical Systems**: Engineers use block diagrams to represent electrical systems and circuitry. They can illustrate the high-level structure of an electrical system, the interaction between different electrical components, and the flow of electrical currents.

    - **Educational Purposes**: Block diagrams are also extensively used in educational materials to explain complex concepts and systems in a simplified manner. They help in breaking down and visualizing scientific theories, engineering principles, and technological systems.

    These examples demonstrate the versatility of block diagrams in providing clear and concise representations of complex systems. Their simplicity and clarity make them a valuable tool for professionals across various fields to communicate complex ideas effectively.

    In the following sections, we will delve into the specifics of creating and manipulating block diagrams using Mermaid, covering everything from basic syntax to advanced configurations and styling.

    Creating block diagrams with Mermaid is straightforward and accessible. This section introduces the basic syntax and structure needed to start building simple diagrams. Understanding these foundational concepts is key to efficiently utilizing Mermaid for more complex diagramming tasks.

    ### Simple Block Diagrams

    #### Basic Structure

    At its core, a block diagram consists of blocks representing different entities or components. In Mermaid, these blocks are easily created using simple text labels. The most basic form of a block diagram can be a series of blocks without any connectors.

    **Example - Simple Block Diagram**:
    To create a simple block diagram with three blocks labeled 'a', 'b', and 'c', the syntax is as follows:

    ```mermaid
    block-beta
    a b c
    ```

    This example will produce a horizontal sequence of three blocks. Each block is automatically spaced and aligned for optimal readability.

    ### Defining the number of columns to use

    #### Column Usage

    While simple block diagrams are linear and straightforward, more complex systems may require a structured layout. Mermaid allows for the organization of blocks into multiple columns, facilitating the creation of more intricate and detailed diagrams.

    **Example - Multi-Column Diagram:**
    In scenarios where you need to distribute blocks across multiple columns, you can specify the number of columns and arrange the blocks accordingly. Here's how to create a block diagram with three columns and four blocks, where the fourth block appears in a second row:

    ```mermaid
    block-beta
    columns 3
    a b c d
    ```

    This syntax instructs Mermaid to arrange the blocks 'a', 'b', 'c', and 'd' across three columns, wrapping to the next row as needed. This feature is particularly useful for representing layered or multi-tiered systems, such as network layers or hierarchical structures.

    These basic building blocks of Mermaid's block diagrams provide a foundation for more complex diagramming. The simplicity of the syntax allows for quick creation and iteration of diagrams, making it an efficient tool for visualizing ideas and concepts. In the next section, we'll explore advanced block configuration options, including setting block widths and creating composite blocks.

    ## 3. Advanced Block Configuration

    Building upon the basics, this section delves into more advanced features of block diagramming in Mermaid. These features allow for greater flexibility and complexity in diagram design, accommodating a wider range of use cases and scenarios.

    ### Setting Block Width

    #### Spanning Multiple Columns

    In more complex diagrams, you may need blocks that span multiple columns to emphasize certain components or to represent larger entities. Mermaid allows for the adjustment of block widths to cover multiple columns, enhancing the diagram's readability and structure.

    **Example - Block Spanning Multiple Columns**:
    To create a block diagram where one block spans across two columns, you can specify the desired width for each block:

    ```mermaid
    block-beta
    columns 3
    a["A label"] b:2 c:2 d
    ```

    In this example, the block labeled "A labels" spans one column, while blocks 'b', 'c' span 2 columns, and 'd' is again allocated its own column. This flexibility in block sizing is crucial for accurately representing systems with components of varying significance or size.

    ### Creating Composite Blocks

    #### Nested Blocks

    Composite blocks, or blocks within blocks, are an advanced feature in Mermaid's block diagram syntax. They allow for the representation of nested or hierarchical systems, where one component encompasses several subcomponents.

    **Example - Composite Blocks:**
    Creating a composite block involves defining a parent block and then nesting other blocks within it. Here's how to define a composite block with nested elements:

    ```mermaid
    block-beta
        block
        D
        end
        A["A: I am a wide one"]
    ```

    In this syntax, 'D' is a nested block within a larger parent block. This feature is particularly useful for depicting complex structures, such as a server with multiple services or a department within a larger organizational framework.

    ### Column Width Dynamics

    #### Adjusting Widths

    Mermaid also allows for dynamic adjustment of column widths based on the content of the blocks. The width of the columns is determined by the widest block in the column, ensuring that the diagram remains balanced and readable.

    **Example - Dynamic Column Widths:**
    In diagrams with varying block sizes, Mermaid automatically adjusts the column widths to fit the largest block in each column. Here's an example:

    ```mermaid
    block-beta
    columns 3
    a:3
    block:group1:2
        columns 2
        h i j k
    end
    g
    block:group2:3
        %% columns auto (default)
        l m n o p q r
    end
    ```

    This example demonstrates how Mermaid dynamically adjusts the width of the columns to accommodate the widest block, in this case, 'a' and the composite block 'e'. This dynamic adjustment is essential for creating visually balanced and easy-to-understand diagrams.

    **Merging Blocks Horizontally:**
    In scenarios where you need to stack blocks horizontally, you can use column width to accomplish the task. Blocks can be arranged vertically by putting them in a single column. Here is how you can create a block diagram in which 4 blocks are stacked on top of each other:

    ```mermaid
    block-beta
    block
        columns 1
        a["A label"] b c d
    end
    ```

    In this example, the width of the merged block dynamically adjusts to the width of the largest child block.

    With these advanced configuration options, Mermaid's block diagrams can be tailored to represent a wide array of complex systems and structures. The flexibility offered by these features enables users to create diagrams that are both informative and visually appealing. In the following sections, we will explore further capabilities, including different block shapes and linking options.

    ## 4. Block Varieties and Shapes

    Mermaid's block diagrams are not limited to standard rectangular shapes. A variety of block shapes are available, allowing for a more nuanced and tailored representation of different types of information or entities. This section outlines the different block shapes you can use in Mermaid and their specific applications.

    ### Standard and Special Block Shapes

    Mermaid supports a range of block shapes to suit different diagramming needs, from basic geometric shapes to more specialized forms.

    #### Example - Round Edged Block

    To create a block with round edges, which can be used to represent a softer or more flexible component:

    ```mermaid
    block-beta
        id1("This is the text in the box")
    ```

    #### Example - Stadium-Shaped Block

    A stadium-shaped block, resembling an elongated circle, can be used for components that are process-oriented:

    ```mermaid
    block-beta
        id1(["This is the text in the box"])
    ```

    #### Example - Subroutine Shape

    For representing subroutines or contained processes, a block with double vertical lines is useful:

    ```mermaid
    block-beta
        id1[["This is the text in the box"]]
    ```

    #### Example - Cylindrical Shape

    The cylindrical shape is ideal for representing databases or storage components:

    ```mermaid
    block-beta
        id1[("Database")]
    ```

    #### Example - Circle Shape

    A circle can be used for centralized or pivotal components:

    ```mermaid
    block-beta
        id1(("This is the text in the circle"))
    ```

    #### Example - Asymmetric, Rhombus, and Hexagon Shapes

    For decision points, use a rhombus, and for unique or specialized processes, asymmetric and hexagon shapes can be utilized:

    **Asymmetric**

    ```mermaid
    block-beta
    id1>"This is the text in the box"]
    ```

    **Rhombus**

    ```mermaid
    block-beta
        id1{"This is the text in the box"}
    ```

    **Hexagon**

    ```mermaid
    block-beta
        id1{{"This is the text in the box"}}
    ```

    #### Example - Parallelogram and Trapezoid Shapes

    Parallelogram and trapezoid shapes are perfect for inputs/outputs and transitional processes:

    ```mermaid
    block-beta
    id1[/"This is the text in the box"/]
    id2[\"This is the text in the box"\]
    A[/"Christmas"\]
    B[\"Go shopping"/]
    ```

    #### Example - Double Circle

    For highlighting critical or high-priority components, a double circle can be effective:

    ```mermaid
    block-beta
        id1((("This is the text in the circle")))
    ```

    ### Block Arrows and Space Blocks

    Mermaid also offers unique shapes like block arrows and space blocks for directional flow and spacing.

    #### Example - Block Arrows

    Block arrows can visually indicate direction or flow within a process:

    ```mermaid
    block-beta
    blockArrowId<["Label"]>(right)
    blockArrowId2<["Label"]>(left)
    blockArrowId3<["Label"]>(up)
    blockArrowId4<["Label"]>(down)
    blockArrowId5<["Label"]>(x)
    blockArrowId6<["Label"]>(y)
    blockArrowId6<["Label"]>(x, down)
    ```

    #### Example - Space Blocks

    Space blocks can be used to create intentional empty spaces in the diagram, which is useful for layout and readability:

    ```mermaid
    block-beta
    columns 3
    a space b
    c   d   e
    ```

    or

    ```mermaid
    block-beta
    ida space:3 idb idc
    ```

    Note that you can set how many columns the space block occupied using the number notation `space:num` where num is a number indicating the num columns width. You can also use `space` which defaults to one column.

    The variety of shapes and special blocks in Mermaid enhances the expressive power of block diagrams, allowing for more accurate and context-specific representations. These options give users the flexibility to create diagrams that are both informative and visually appealing. In the next sections, we will explore the ways to connect these blocks and customize their appearance.

    ### Standard and Special Block Shapes

    Discuss the various shapes available for blocks, including standard shapes and special forms like block arrows and space blocks.

    ## 5. Connecting Blocks with Edges

    One of the key features of block diagrams in Mermaid is the ability to connect blocks using various types of edges or links. This section explores the different ways blocks can be interconnected to represent relationships and flows between components.

    ### Basic Linking and Arrow Types

    The most fundamental aspect of connecting blocks is the use of arrows or links. These connectors depict the relationships or the flow of information between the blocks. Mermaid offers a range of arrow types to suit different diagramming needs.

    **Example - Basic Links**

    A simple link with an arrow can be created to show direction or flow from one block to another:

    ```mermaid
    block-beta
    A space B
    A-->B
    ```

    This example illustrates a direct connection from block 'A' to block 'B', using a straightforward arrow.

    This syntax creates a line connecting 'A' and 'B', implying a relationship or connection without indicating a specific direction.

    ### Text on Links

    In addition to connecting blocks, it's often necessary to describe or label the relationship. Mermaid allows for the inclusion of text on links, providing context to the connections.

    Example - Text with Links
    To add text to a link, the syntax includes the text within the link definition:

    ```mermaid
    block-beta
    A space:2 B
    A-- "X" -->B
    ```

    This example show how to add descriptive text to the links, enhancing the information conveyed by the diagram.

    Example - Edges and Styles:

    ```mermaid
    block-beta
    columns 1
    db(("DB"))
    blockArrowId6<["&nbsp;&nbsp;&nbsp;"]>(down)
    block:ID
        A
        B["A wide one in the middle"]
        C
    end
    space
    D
    ID --> D
    C --> D
    style B fill:#939,stroke:#333,stroke-width:4px
    ```

    ## 6. Styling and Customization

    Beyond the structure and layout of block diagrams, Mermaid offers extensive styling options. These customization features allow for the creation of more visually distinctive and informative diagrams. This section covers how to apply individual styles to blocks and how to use classes for consistent styling across multiple elements.

    ### Individual Block Styling

    Mermaid enables detailed styling of individual blocks, allowing you to apply various CSS properties such as color, stroke, and border thickness. This feature is especially useful for highlighting specific parts of a diagram or for adhering to certain visual themes.

    #### Example - Styling a Single Block

    To apply custom styles to a block, you can use the `style` keyword followed by the block identifier and the desired CSS properties:

    ```mermaid
    block-beta
    id1 space id2
    id1("Start")-->id2("Stop")
    style id1 fill:#636,stroke:#333,stroke-width:4px
    style id2 fill:#bbf,stroke:#f66,stroke-width:2px,color:#fff,stroke-dasharray: 5 5
    ```

    In this example, a class named 'blue' is defined and applied to block 'A', while block 'B' receives individual styling. This demonstrates the flexibility of Mermaid in applying both shared and unique styles within the same diagram.

    The ability to style blocks individually or through classes provides a powerful tool for enhancing the visual impact and clarity of block diagrams. Whether emphasizing certain elements or maintaining a cohesive design across the diagram, these styling capabilities are central to effective diagramming. The next sections will present practical examples and use cases, followed by tips for troubleshooting common issues.

    ### 7. Practical Examples and Use Cases

    The versatility of Mermaid's block diagrams becomes evident when applied to real-world scenarios. This section provides practical examples demonstrating the application of various features discussed in previous sections. These examples showcase how block diagrams can be used to represent complex systems and processes in an accessible and informative manner.

    ### Detailed Examples Illustrating Various Features

    Combining the elements of structure, linking, and styling, we can create comprehensive diagrams that serve specific purposes in different contexts.

    #### Example - System Architecture

    Illustrating a simple software system architecture with interconnected components:

    ```mermaid
    block-beta
    columns 3
    Frontend blockArrowId6<[" "]>(right) Backend
    space:2 down<[" "]>(down)
    Disk left<[" "]>(left) Database[("Database")]

    classDef front fill:#696,stroke:#333;
    classDef back fill:#969,stroke:#333;
    class Frontend front
    class Backend,Database back
    ```

    This example shows a basic architecture with a frontend, backend, and database. The blocks are styled to differentiate between types of components.

    #### Example - Business Process Flow

    Representing a business process flow with decision points and multiple stages:

    ```mermaid
    block-beta
    columns 3
    Start(("Start")) space:2
    down<[" "]>(down) space:2
    Decision{{"Make Decision"}} right<["Yes"]>(right) Process1["Process A"]
    downAgain<["No"]>(down) space r3<["Done"]>(down)
    Process2["Process B"] r2<["Done"]>(right) End(("End"))

    style Start fill:#969;
    style End fill:#696;
    ```

    These practical examples and scenarios underscore the utility of Mermaid block diagrams in simplifying and effectively communicating complex information across various domains.

    The next section, 'Troubleshooting and Common Issues', will provide insights into resolving common challenges encountered when working with Mermaid block diagrams, ensuring a smooth diagramming experience.

    ## 8. Troubleshooting and Common Issues

    Working with Mermaid block diagrams can sometimes present challenges, especially as the complexity of the diagrams increases. This section aims to provide guidance on resolving common issues and offers tips for managing more intricate diagram structures.

    ### Common Syntax Errors

    Understanding and avoiding common syntax errors is key to a smooth experience with Mermaid diagrams.

    #### Example - Incorrect Linking

    A common mistake is incorrect linking syntax, which can lead to unexpected results or broken diagrams:

    ```
    block-beta
    A - B
    ```

    **Correction**:
    Ensure that links between blocks are correctly specified with arrows (--> or ---) to define the direction and type of connection. Also remember that one of the fundaments for block diagram is to give the author full control of where the boxes are positioned so in the example you need to add a space between the boxes:

    ```mermaid
    block-beta
    A space B
    A --> B
    ```

    #### Example - Misplaced Styling

    Applying styles in the wrong context or with incorrect syntax can lead to blocks not being styled as intended:

    ```mermaid
    block-beta
        A
        style A fill#969;
    ```

    **Correction:**
    Correct the syntax by ensuring proper separation of style properties with commas and using the correct CSS property format:

    ```mermaid
    block-beta
    A
    style A fill:#969,stroke:#333;

    ```

    ### Tips for Complex Diagram Structures

    Managing complexity in Mermaid diagrams involves planning and employing best practices.

    #### Modular Design

    Break down complex diagrams into smaller, more manageable components. This approach not only makes the diagram easier to understand but also simplifies the creation and maintenance process.

    #### Consistent Styling

    Use classes to maintain consistent styling across similar elements. This not only saves time but also ensures a cohesive and professional appearance.

    #### Comments and Documentation

    Use comments with `%%` within the Mermaid syntax to document the purpose of various parts of the diagram. This practice is invaluable for maintaining clarity, especially when working in teams or returning to a diagram after some time.

    With these troubleshooting tips and best practices, you can effectively manage and resolve common issues in Mermaid block diagrams. The final section, 'Conclusion', will summarize the key points covered in this documentation and invite user feedback for continuous improvement.
    """

def c4_diagram(type: str):
    prefix = prompt_prefix(type)
    return prefix + """

    ```mermaid
        C4Context
        title System Context diagram for Internet Banking System
        Enterprise_Boundary(b0, "BankBoundary0") {
            Person(customerA, "Banking Customer A", "A customer of the bank, with personal bank accounts.")
            Person(customerB, "Banking Customer B")
            Person_Ext(customerC, "Banking Customer C", "desc")

            Person(customerD, "Banking Customer D", "A customer of the bank, <br/> with personal bank accounts.")

            System(SystemAA, "Internet Banking System", "Allows customers to view information about their bank accounts, and make payments.")

            Enterprise_Boundary(b1, "BankBoundary") {

            SystemDb_Ext(SystemE, "Mainframe Banking System", "Stores all of the core banking information about customers, accounts, transactions, etc.")

            System_Boundary(b2, "BankBoundary2") {
                System(SystemA, "Banking System A")
                System(SystemB, "Banking System B", "A system of the bank, with personal bank accounts. next line.")
            }

            System_Ext(SystemC, "E-mail system", "The internal Microsoft Exchange e-mail system.")
            SystemDb(SystemD, "Banking System D Database", "A system of the bank, with personal bank accounts.")

            Boundary(b3, "BankBoundary3", "boundary") {
                SystemQueue(SystemF, "Banking System F Queue", "A system of the bank.")
                SystemQueue_Ext(SystemG, "Banking System G Queue", "A system of the bank, with personal bank accounts.")
            }
            }
        }

        BiRel(customerA, SystemAA, "Uses")
        BiRel(SystemAA, SystemE, "Uses")
        Rel(SystemAA, SystemC, "Sends e-mails", "SMTP")
        Rel(SystemC, customerA, "Sends e-mails to")

        UpdateElementStyle(customerA, $fontColor="red", $bgColor="grey", $borderColor="red")
        UpdateRelStyle(customerA, SystemAA, $textColor="blue", $lineColor="blue", $offsetX="5")
        UpdateRelStyle(SystemAA, SystemE, $textColor="blue", $lineColor="blue", $offsetY="-10")
        UpdateRelStyle(SystemAA, SystemC, $textColor="blue", $lineColor="blue", $offsetY="-40", $offsetX="-50")
        UpdateRelStyle(SystemC, customerA, $textColor="red", $lineColor="red", $offsetX="-50", $offsetY="20")

        UpdateLayoutConfig($c4ShapeInRow="3", $c4BoundaryInRow="1")


    ```

    5 types of C4 charts are supported.

    - System Context (C4Context)
    - Container diagram (C4Container)
    - Component diagram (C4Component)
    - Dynamic diagram (C4Dynamic)
    - Deployment diagram (C4Deployment)

    Please refer to the linked document [C4-PlantUML syntax](https://github.com/plantuml-stdlib/C4-PlantUML/blob/master/README.md) for how to write the C4 diagram.

    C4 diagram is fixed style, such as css color, so different css is not provided under different skins.
    updateElementStyle and UpdateElementStyle are written in the diagram last part. updateElementStyle is inconsistent with the original definition and updates the style of the relationship, including the offset of the text label relative to the original position.

    The layout does not use a fully automated layout algorithm. The position of shapes is adjusted by changing the order in which statements are written. So there is no plan to support the following Layout statements.
    The number of shapes per row and the number of boundaries can be adjusted using UpdateLayoutConfig.

    - Layout
    - Lay_U, Lay_Up
    - Lay_D, Lay_Down
    - Lay_L, Lay_Left
    - Lay_R, Lay_Right

    The following unfinished features are not supported in the short term.

    - [ ] sprite
    - [ ] tags
    - [ ] link
    - [ ] Legend

    - [x] System Context

    - [x] Person(alias, label, ?descr, ?sprite, ?tags, $link)
    - [x] Person_Ext
    - [x] System(alias, label, ?descr, ?sprite, ?tags, $link)
    - [x] SystemDb
    - [x] SystemQueue
    - [x] System_Ext
    - [x] SystemDb_Ext
    - [x] SystemQueue_Ext
    - [x] Boundary(alias, label, ?type, ?tags, $link)
    - [x] Enterprise_Boundary(alias, label, ?tags, $link)
    - [x] System_Boundary

    - [x] Container diagram

    - [x] Container(alias, label, ?techn, ?descr, ?sprite, ?tags, $link)
    - [x] ContainerDb
    - [x] ContainerQueue
    - [x] Container_Ext
    - [x] ContainerDb_Ext
    - [x] ContainerQueue_Ext
    - [x] Container_Boundary(alias, label, ?tags, $link)

    - [x] Component diagram

    - [x] Component(alias, label, ?techn, ?descr, ?sprite, ?tags, $link)
    - [x] ComponentDb
    - [x] ComponentQueue
    - [x] Component_Ext
    - [x] ComponentDb_Ext
    - [x] ComponentQueue_Ext

    - [x] Dynamic diagram

    - [x] RelIndex(index, from, to, label, ?tags, $link)

    - [x] Deployment diagram

    - [x] Deployment_Node(alias, label, ?type, ?descr, ?sprite, ?tags, $link)
    - [x] Node(alias, label, ?type, ?descr, ?sprite, ?tags, $link): short name of Deployment_Node()
    - [x] Node_L(alias, label, ?type, ?descr, ?sprite, ?tags, $link): left aligned Node()
    - [x] Node_R(alias, label, ?type, ?descr, ?sprite, ?tags, $link): right aligned Node()

    - [x] Relationship Types

    - [x] Rel(from, to, label, ?techn, ?descr, ?sprite, ?tags, $link)
    - [x] BiRel (bidirectional relationship)
    - [x] Rel_U, Rel_Up
    - [x] Rel_D, Rel_Down
    - [x] Rel_L, Rel_Left
    - [x] Rel_R, Rel_Right
    - [x] Rel_Back
    - [x] RelIndex \* Compatible with C4-PlantUML syntax, but ignores the index parameter. The sequence number is determined by the order in which the rel statements are written.

    - [ ] Custom tags/stereotypes support and skin param updates
    - [ ] AddElementTag(tagStereo, ?bgColor, ?fontColor, ?borderColor, ?shadowing, ?shape, ?sprite, ?techn, ?legendText, ?legendSprite): Introduces a new element tag. The styles of the tagged elements are updated and the tag is displayed in the calculated legend.
    - [ ] AddRelTag(tagStereo, ?textColor, ?lineColor, ?lineStyle, ?sprite, ?techn, ?legendText, ?legendSprite): Introduces a new Relationship tag. The styles of the tagged relationships are updated and the tag is displayed in the calculated legend.
    - [x] UpdateElementStyle(elementName, ?bgColor, ?fontColor, ?borderColor, ?shadowing, ?shape, ?sprite, ?techn, ?legendText, ?legendSprite): This call updates the default style of the elements (component, ...) and creates no additional legend entry.
    - [x] UpdateRelStyle(from, to, ?textColor, ?lineColor, ?offsetX, ?offsetY): This call updates the default relationship colors and creates no additional legend entry. Two new parameters, offsetX and offsetY, are added to set the offset of the original position of the text.
    - [ ] RoundedBoxShape(): This call returns the name of the rounded box shape and can be used as ?shape argument.
    - [ ] EightSidedShape(): This call returns the name of the eight sided shape and can be used as ?shape argument.
    - [ ] DashedLine(): This call returns the name of the dashed line and can be used as ?lineStyle argument.
    - [ ] DottedLine(): This call returns the name of the dotted line and can be used as ?lineStyle argument.
    - [ ] BoldLine(): This call returns the name of the bold line and can be used as ?lineStyle argument.
    - [x] UpdateLayoutConfig(?c4ShapeInRow, ?c4BoundaryInRow): New. This call updates the default c4ShapeInRow(4) and c4BoundaryInRow(2).

    There are two ways to assign parameters with question marks. One uses the non-named parameter assignment method in the order of the parameters, and the other uses the named parameter assignment method, where the name must start with a $ symbol.

    Example: UpdateRelStyle(from, to, ?textColor, ?lineColor, ?offsetX, ?offsetY)

    ```
    UpdateRelStyle(customerA, bankA, "red", "blue", "-40", "60")
    UpdateRelStyle(customerA, bankA, $offsetX="-40", $offsetY="60", $lineColor="blue", $textColor="red")
    UpdateRelStyle(customerA, bankA, $offsetY="60")

    ```

    ## C4 System Context Diagram (C4Context)

    ```mermaid
        C4Context
        title System Context diagram for Internet Banking System
        Enterprise_Boundary(b0, "BankBoundary0") {
            Person(customerA, "Banking Customer A", "A customer of the bank, with personal bank accounts.")
            Person(customerB, "Banking Customer B")
            Person_Ext(customerC, "Banking Customer C", "desc")

            Person(customerD, "Banking Customer D", "A customer of the bank, <br/> with personal bank accounts.")

            System(SystemAA, "Internet Banking System", "Allows customers to view information about their bank accounts, and make payments.")

            Enterprise_Boundary(b1, "BankBoundary") {

            SystemDb_Ext(SystemE, "Mainframe Banking System", "Stores all of the core banking information about customers, accounts, transactions, etc.")

            System_Boundary(b2, "BankBoundary2") {
                System(SystemA, "Banking System A")
                System(SystemB, "Banking System B", "A system of the bank, with personal bank accounts. next line.")
            }

            System_Ext(SystemC, "E-mail system", "The internal Microsoft Exchange e-mail system.")
            SystemDb(SystemD, "Banking System D Database", "A system of the bank, with personal bank accounts.")

            Boundary(b3, "BankBoundary3", "boundary") {
                SystemQueue(SystemF, "Banking System F Queue", "A system of the bank.")
                SystemQueue_Ext(SystemG, "Banking System G Queue", "A system of the bank, with personal bank accounts.")
            }
            }
        }

        BiRel(customerA, SystemAA, "Uses")
        BiRel(SystemAA, SystemE, "Uses")
        Rel(SystemAA, SystemC, "Sends e-mails", "SMTP")
        Rel(SystemC, customerA, "Sends e-mails to")

        UpdateElementStyle(customerA, $fontColor="red", $bgColor="grey", $borderColor="red")
        UpdateRelStyle(customerA, SystemAA, $textColor="blue", $lineColor="blue", $offsetX="5")
        UpdateRelStyle(SystemAA, SystemE, $textColor="blue", $lineColor="blue", $offsetY="-10")
        UpdateRelStyle(SystemAA, SystemC, $textColor="blue", $lineColor="blue", $offsetY="-40", $offsetX="-50")
        UpdateRelStyle(SystemC, customerA, $textColor="red", $lineColor="red", $offsetX="-50", $offsetY="20")

        UpdateLayoutConfig($c4ShapeInRow="3", $c4BoundaryInRow="1")

    ```

    ## C4 Container diagram (C4Container)

    ```mermaid
        C4Container
        title Container diagram for Internet Banking System

        System_Ext(email_system, "E-Mail System", "The internal Microsoft Exchange system", $tags="v1.0")
        Person(customer, Customer, "A customer of the bank, with personal bank accounts", $tags="v1.0")

        Container_Boundary(c1, "Internet Banking") {
            Container(spa, "Single-Page App", "JavaScript, Angular", "Provides all the Internet banking functionality to customers via their web browser")
            Container_Ext(mobile_app, "Mobile App", "C#, Xamarin", "Provides a limited subset of the Internet banking functionality to customers via their mobile device")
            Container(web_app, "Web Application", "Java, Spring MVC", "Delivers the static content and the Internet banking SPA")
            ContainerDb(database, "Database", "SQL Database", "Stores user registration information, hashed auth credentials, access logs, etc.")
            ContainerDb_Ext(backend_api, "API Application", "Java, Docker Container", "Provides Internet banking functionality via API")

        }

        System_Ext(banking_system, "Mainframe Banking System", "Stores all of the core banking information about customers, accounts, transactions, etc.")

        Rel(customer, web_app, "Uses", "HTTPS")
        UpdateRelStyle(customer, web_app, $offsetY="60", $offsetX="90")
        Rel(customer, spa, "Uses", "HTTPS")
        UpdateRelStyle(customer, spa, $offsetY="-40")
        Rel(customer, mobile_app, "Uses")
        UpdateRelStyle(customer, mobile_app, $offsetY="-30")

        Rel(web_app, spa, "Delivers")
        UpdateRelStyle(web_app, spa, $offsetX="130")
        Rel(spa, backend_api, "Uses", "async, JSON/HTTPS")
        Rel(mobile_app, backend_api, "Uses", "async, JSON/HTTPS")
        Rel_Back(database, backend_api, "Reads from and writes to", "sync, JDBC")

        Rel(email_system, customer, "Sends e-mails to")
        UpdateRelStyle(email_system, customer, $offsetX="-45")
        Rel(backend_api, email_system, "Sends e-mails using", "sync, SMTP")
        UpdateRelStyle(backend_api, email_system, $offsetY="-60")
        Rel(backend_api, banking_system, "Uses", "sync/async, XML/HTTPS")
        UpdateRelStyle(backend_api, banking_system, $offsetY="-50", $offsetX="-140")

    ```

    ## C4 Component diagram (C4Component)

    ```mermaid
        C4Component
        title Component diagram for Internet Banking System - API Application

        Container(spa, "Single Page Application", "javascript and angular", "Provides all the internet banking functionality to customers via their web browser.")
        Container(ma, "Mobile App", "Xamarin", "Provides a limited subset to the internet banking functionality to customers via their mobile mobile device.")
        ContainerDb(db, "Database", "Relational Database Schema", "Stores user registration information, hashed authentication credentials, access logs, etc.")
        System_Ext(mbs, "Mainframe Banking System", "Stores all of the core banking information about customers, accounts, transactions, etc.")

        Container_Boundary(api, "API Application") {
            Component(sign, "Sign In Controller", "MVC Rest Controller", "Allows users to sign in to the internet banking system")
            Component(accounts, "Accounts Summary Controller", "MVC Rest Controller", "Provides customers with a summary of their bank accounts")
            Component(security, "Security Component", "Spring Bean", "Provides functionality related to singing in, changing passwords, etc.")
            Component(mbsfacade, "Mainframe Banking System Facade", "Spring Bean", "A facade onto the mainframe banking system.")

            Rel(sign, security, "Uses")
            Rel(accounts, mbsfacade, "Uses")
            Rel(security, db, "Read & write to", "JDBC")
            Rel(mbsfacade, mbs, "Uses", "XML/HTTPS")
        }

        Rel_Back(spa, sign, "Uses", "JSON/HTTPS")
        Rel(spa, accounts, "Uses", "JSON/HTTPS")

        Rel(ma, sign, "Uses", "JSON/HTTPS")
        Rel(ma, accounts, "Uses", "JSON/HTTPS")

        UpdateRelStyle(spa, sign, $offsetY="-40")
        UpdateRelStyle(spa, accounts, $offsetX="40", $offsetY="40")

        UpdateRelStyle(ma, sign, $offsetX="-90", $offsetY="40")
        UpdateRelStyle(ma, accounts, $offsetY="-40")

            UpdateRelStyle(sign, security, $offsetX="-160", $offsetY="10")
            UpdateRelStyle(accounts, mbsfacade, $offsetX="140", $offsetY="10")
            UpdateRelStyle(security, db, $offsetY="-40")
            UpdateRelStyle(mbsfacade, mbs, $offsetY="-40")

    ```

    ## C4 Dynamic diagram (C4Dynamic)

    ```mermaid
        C4Dynamic
        title Dynamic diagram for Internet Banking System - API Application

        ContainerDb(c4, "Database", "Relational Database Schema", "Stores user registration information, hashed authentication credentials, access logs, etc.")
        Container(c1, "Single-Page Application", "JavaScript and Angular", "Provides all of the Internet banking functionality to customers via their web browser.")
        Container_Boundary(b, "API Application") {
        Component(c3, "Security Component", "Spring Bean", "Provides functionality Related to signing in, changing passwords, etc.")
        Component(c2, "Sign In Controller", "Spring MVC Rest Controller", "Allows users to sign in to the Internet Banking System.")
        }
        Rel(c1, c2, "Submits credentials to", "JSON/HTTPS")
        Rel(c2, c3, "Calls isAuthenticated() on")
        Rel(c3, c4, "select * from users where username = ?", "JDBC")

        UpdateRelStyle(c1, c2, $textColor="red", $offsetY="-40")
        UpdateRelStyle(c2, c3, $textColor="red", $offsetX="-40", $offsetY="60")
        UpdateRelStyle(c3, c4, $textColor="red", $offsetY="-40", $offsetX="10")

    ```

    ## C4 Deployment diagram (C4Deployment)

    ```mermaid
        C4Deployment
        title Deployment Diagram for Internet Banking System - Live

        Deployment_Node(mob, "Customer's mobile device", "Apple IOS or Android"){
            Container(mobile, "Mobile App", "Xamarin", "Provides a limited subset of the Internet Banking functionality to customers via their mobile device.")
        }

        Deployment_Node(comp, "Customer's computer", "Microsoft Windows or Apple macOS"){
            Deployment_Node(browser, "Web Browser", "Google Chrome, Mozilla Firefox,<br/> Apple Safari or Microsoft Edge"){
                Container(spa, "Single Page Application", "JavaScript and Angular", "Provides all of the Internet Banking functionality to customers via their web browser.")
            }
        }

        Deployment_Node(plc, "Big Bank plc", "Big Bank plc data center"){
            Deployment_Node(dn, "bigbank-api*** x8", "Ubuntu 16.04 LTS"){
                Deployment_Node(apache, "Apache Tomcat", "Apache Tomcat 8.x"){
                    Container(api, "API Application", "Java and Spring MVC", "Provides Internet Banking functionality via a JSON/HTTPS API.")
                }
            }
            Deployment_Node(bb2, "bigbank-web*** x4", "Ubuntu 16.04 LTS"){
                Deployment_Node(apache2, "Apache Tomcat", "Apache Tomcat 8.x"){
                    Container(web, "Web Application", "Java and Spring MVC", "Delivers the static content and the Internet Banking single page application.")
                }
            }
            Deployment_Node(bigbankdb01, "bigbank-db01", "Ubuntu 16.04 LTS"){
                Deployment_Node(oracle, "Oracle - Primary", "Oracle 12c"){
                    ContainerDb(db, "Database", "Relational Database Schema", "Stores user registration information, hashed authentication credentials, access logs, etc.")
                }
            }
            Deployment_Node(bigbankdb02, "bigbank-db02", "Ubuntu 16.04 LTS") {
                Deployment_Node(oracle2, "Oracle - Secondary", "Oracle 12c") {
                    ContainerDb(db2, "Database", "Relational Database Schema", "Stores user registration information, hashed authentication credentials, access logs, etc.")
                }
            }
        }

        Rel(mobile, api, "Makes API calls to", "json/HTTPS")
        Rel(spa, api, "Makes API calls to", "json/HTTPS")
        Rel_U(web, spa, "Delivers to the customer's web browser")
        Rel(api, db, "Reads from and writes to", "JDBC")
        Rel(api, db2, "Reads from and writes to", "JDBC")
        Rel_R(db, db2, "Replicates data to")

        UpdateRelStyle(spa, api, $offsetY="-40")
        UpdateRelStyle(web, spa, $offsetY="-40")
        UpdateRelStyle(api, db, $offsetY="-20", $offsetX="5")
        UpdateRelStyle(api, db2, $offsetX="-40", $offsetY="-20")
        UpdateRelStyle(db, db2, $offsetY="-10")

    ```
    """

def kanban(type: str):
    prefix = prompt_prefix(type)
    return prefix + """
    Mermaid's Kanban diagram allows you to create visual representations of tasks moving through different stages of a workflow. This guide explains how to use the Kanban diagram syntax, based on the provided example.

    ## Overview

    A Kanban diagram in Mermaid starts with the kanban keyword, followed by the definition of columns (stages) and tasks within those columns.

    ```mermaid-example
    kanban
    column1[Column Title]
        task1[Task Description]
    ```

    ## Defining Columns

    Columns represent the different stages in your workflow, such as “Todo,” “In Progress,” “Done,” etc. Each column is defined using a unique identifier and a title enclosed in square brackets.

    **Syntax:**

    ```
    columnId[Column Title]
    ```

    - columnId: A unique identifier for the column.
    - [Column Title]: The title displayed on the column header.

    Like this `id1[Todo]`

    ## Adding Tasks to Columns

    Tasks are listed under their respective columns with an indentation. Each task also has a unique identifier and a description enclosed in square brackets.

    **Syntax:**

    ```
    taskId[Task Description]
    ```

        •	taskId: A unique identifier for the task.
        •	[Task Description]: The description of the task.

    **Example:**

    ```
    docs[Create Documentation]
    ```

    ## Adding Metadata to Tasks

    You can include additional metadata for each task using the @{ ... } syntax. Metadata can contain key-value pairs like assigned, ticket, priority, etc. This will be rendered added to the rendering of the node.

    ## Supported Metadata Keys

        •	assigned: Specifies who is responsible for the task.
        •	ticket: Links the task to a ticket or issue number.
        •	priority: Indicates the urgency of the task. Allowed values: 'Very High', 'High', 'Low' and 'Very Low'

    ```mermaid-example
    kanban
    todo[Todo]
    id3[Update Database Function]@{ ticket: MC-2037, assigned: 'knsv', priority: 'High' }
    ```

    ## Configuration Options

    You can customize the Kanban diagram using a configuration block at the beginning of your markdown file. This is useful for setting global settings like a base URL for tickets. Currently there is one configuration option for kanban diagrams `ticketBaseUrl`. This can be set as in the the following example:

    ```yaml
    ---
    config:
    kanban:
        ticketBaseUrl: 'https://yourproject.atlassian.net/browse/#TICKET#'
    ---
    ```

    When the kanban item has an assigned ticket number the ticket number in the diagram will have a link to an external system where the ticket is defined. The `ticketBaseUrl` sets the base URL to the external system and #TICKET# is replaced with the ticket value from task metadata to create a valid link.

    ## Full Example

    Below is the full Kanban diagram based on the provided example:

    ```mermaid-example
    ---
    config:
    kanban:
        ticketBaseUrl: 'https://mermaidchart.atlassian.net/browse/#TICKET#'
    ---
    kanban
    Todo
        [Create Documentation]
        docs[Create Blog about the new diagram]
    [In progress]
        id6[Create renderer so that it works in all cases. We also add som extra text here for testing purposes. And some more just for the extra flare.]
    id9[Ready for deploy]
        id8[Design grammar]@{ assigned: 'knsv' }
    id10[Ready for test]
        id4[Create parsing tests]@{ ticket: MC-2038, assigned: 'K.Sveidqvist', priority: 'High' }
        id66[last item]@{ priority: 'Very Low', assigned: 'knsv' }
    id11[Done]
        id5[define getData]
        id2[Title of diagram is more than 100 chars when user duplicates diagram with 100 char]@{ ticket: MC-2036, priority: 'Very High'}
        id3[Update DB function]@{ ticket: MC-2037, assigned: knsv, priority: 'High' }

    id12[Can't reproduce]
        id3[Weird flickering in Firefox]
    ```

    In conclusion, creating a Kanban diagram in Mermaid is a straightforward process that effectively visualizes your workflow. Start by using the kanban keyword to initiate the diagram. Define your columns with unique identifiers and titles to represent different stages of your project. Under each column, list your tasks—also with unique identifiers—and provide detailed descriptions as needed. Remember that proper indentation is crucial; tasks must be indented under their parent columns to maintain the correct structure.

    You can enhance your diagram by adding optional metadata to tasks using the @{ ... } syntax, which allows you to include additional context such as assignee, ticket numbers, and priority levels. For further customization, utilize the configuration block at the top of your file to set global options like ticketBaseUrl for linking tickets directly from your diagram.

    By adhering to these guidelines—ensuring unique identifiers, proper indentation, and utilizing metadata and configuration options—you can create a comprehensive and customized Kanban board that effectively maps out your project’s workflow using Mermaid.
    """

def packet(type: str):
    prefix = prompt_prefix(type)
    return prefix + """
    A packet diagram is a visual representation used to illustrate the structure and contents of a network packet. Network packets are the fundamental units of data transferred over a network.

    ## Usage

    This diagram type is particularly useful for developers, network engineers, educators, and students who require a clear and concise way to represent the structure of network packets.

    ## Syntax

    ```md
    packet-beta
    start: "Block name" %% Single-bit block
    start-end: "Block name" %% Multi-bit blocks
    ... More Fields ...
    ```

    ## Examples

    ```mermaid-example
    ---
    title: "TCP Packet"
    ---
    packet-beta
    0-15: "Source Port"
    16-31: "Destination Port"
    32-63: "Sequence Number"
    64-95: "Acknowledgment Number"
    96-99: "Data Offset"
    100-105: "Reserved"
    106: "URG"
    107: "ACK"
    108: "PSH"
    109: "RST"
    110: "SYN"
    111: "FIN"
    112-127: "Window"
    128-143: "Checksum"
    144-159: "Urgent Pointer"
    160-191: "(Options and Padding)"
    192-255: "Data (variable length)"
    ```

    ```mermaid-example
    packet-beta
    title UDP Packet
    0-15: "Source Port"
    16-31: "Destination Port"
    32-47: "Length"
    48-63: "Checksum"
    64-95: "Data (variable length)"
    ```

    ## Details of Syntax

    - **Ranges**: Each line after the title represents a different field in the packet. The range (e.g., `0-15`) indicates the bit positions in the packet.
    - **Field Description**: A brief description of what the field represents, enclosed in quotes.

    ## Configuration

    Please refer to the [configuration](/config/schema-docs/config-defs-packet-diagram-config.html) guide for details.

    <!--

    Theme variables are not currently working due to a mermaid bug. The passed values are not being propagated into styles function.

    ## Theme Variables

    | Property         | Description                | Default Value |
    | ---------------- | -------------------------- | ------------- |
    | byteFontSize     | Font size of the bytes     | '10px'        |
    | startByteColor   | Color of the starting byte | 'black'       |
    | endByteColor     | Color of the ending byte   | 'black'       |
    | labelColor       | Color of the labels        | 'black'       |
    | labelFontSize    | Font size of the labels    | '12px'        |
    | titleColor       | Color of the title         | 'black'       |
    | titleFontSize    | Font size of the title     | '14px'        |
    | blockStrokeColor | Color of the block stroke  | 'black'       |
    | blockStrokeWidth | Width of the block stroke  | '1'           |
    | blockFillColor   | Fill color of the block    | '#efefef'     |

    ## Example on config and theme

    ```mermaid-example
    ---
    config:
    packet:
        showBits: true
    themeVariables:
        packet:
        startByteColor: red
    ---
    packet-beta
    0-15: "Source Port"
    16-31: "Destination Port"
    32-63: "Sequence Number"
    ```

    -->
    """

def radar(type: str):
    prefix = prompt_prefix(type)
    return prefix + """
    A radar diagram is a simple way to plot low-dimensional data in a circular format.

    It is also known as a **radar chart**, **spider chart**, **star chart**, **cobweb chart**, **polar chart**, or **Kiviat diagram**.

    ## Usage

    This diagram type is particularly useful for developers, data scientists, and engineers who require a clear and concise way to represent data in a circular format.

    It is commonly used to graphically summarize and compare the performance of multiple entities across multiple dimensions.

    ## Syntax

    ```md
    radar-beta
    axis A, B, C, D, E
    curve c1{1,2,3,4,5}
    curve c2{5,4,3,2,1}
    ... More Fields ...
    ```

    ## Examples

    ```mermaid-example
    ---
    title: "Grades"
    ---
    radar-beta
    axis m["Math"], s["Science"], e["English"]
    axis h["History"], g["Geography"], a["Art"]
    curve a["Alice"]{85, 90, 80, 70, 75, 90}
    curve b["Bob"]{70, 75, 85, 80, 90, 85}

    max 100
    min 0
    ```

    ```mermaid-example
    radar-beta
    title Restaurant Comparison
    axis food["Food Quality"], service["Service"], price["Price"]
    axis ambiance["Ambiance"],

    curve a["Restaurant A"]{4, 3, 2, 4}
    curve b["Restaurant B"]{3, 4, 3, 3}
    curve c["Restaurant C"]{2, 3, 4, 2}
    curve d["Restaurant D"]{2, 2, 4, 3}

    graticule polygon
    max 5

    ```

    ## Details of Syntax

    ### Title

    `title`: The title is an optional field that allows to render a title at the top of the radar diagram.

    ```
    radar-beta
    title Title of the Radar Diagram
    ...
    ```

    ### Axis

    `axis`: The axis keyword is used to define the axes of the radar diagram.

    Each axis is represented by an ID and an optional label.

    Multiple axes can be defined in a single line.

    ```
    radar-beta
    axis id1["Label1"]
    axis id2["Label2"], id3["Label3"]
    ...
    ```

    ### Curve

    `curve`: The curve keyword is used to define the data points for a curve in the radar diagram.

    Each curve is represented by an ID, an optional label, and a list of values.

    Values can be defined by a list of numbers or a list of key-value pairs. If key-value pairs are used, the key represents the axis ID and the value represents the data point. Else, the data points are assumed to be in the order of the axes defined.

    Multiple curves can be defined in a single line.

    ```
    radar-beta
    axis axis1, axis2, axis3
    curve id1["Label1"]{1, 2, 3}
    curve id2["Label2"]{4, 5, 6}, id3{7, 8, 9}
    curve id4{ axis3: 30, axis1: 20, axis2: 10 }
    ...
    ```

    ### Options

    - `showLegend`: The showLegend keyword is used to show or hide the legend in the radar diagram. The legend is shown by default.
    - `max`: The maximum value for the radar diagram. This is used to scale the radar diagram. If not provided, the maximum value is calculated from the data points.
    - `min`: The minimum value for the radar diagram. This is used to scale the radar diagram. If not provided, the minimum value is `0`.
    - `graticule`: The graticule keyword is used to define the type of graticule to be rendered in the radar diagram. The graticule can be `circle` or `polygon`. If not provided, the default graticule is `circle`.
    - `ticks`: The ticks keyword is used to define the number of ticks on the graticule. It is the number of concentric circles or polygons drawn to indicate the scale of the radar diagram. If not provided, the default number of ticks is `5`.

    ```
    radar-beta
    ...
    showLegend true
    max 100
    min 0
    graticule circle
    ticks 5
    ...
    ```

    ## Configuration

    Please refer to the [configuration](/config/schema-docs/config-defs-radar-diagram-config.html) guide for details.

    | Parameter       | Description                              | Default Value |
    | --------------- | ---------------------------------------- | ------------- |
    | width           | Width of the radar diagram               | `600`         |
    | height          | Height of the radar diagram              | `600`         |
    | marginTop       | Top margin of the radar diagram          | `50`          |
    | marginBottom    | Bottom margin of the radar diagram       | `50`          |
    | marginLeft      | Left margin of the radar diagram         | `50`          |
    | marginRight     | Right margin of the radar diagram        | `50`          |
    | axisScaleFactor | Scale factor for the axis                | `1`           |
    | axisLabelFactor | Factor to adjust the axis label position | `1.05`        |
    | curveTension    | Tension for the rounded curves           | `0.17`        |

    ## Theme Variables

    ### Global Theme Variables

    ```note
    The default values for these variables depend on the theme used. To override the default values, set the desired values in the themeVariables section of the configuration:
    %%{init: {"themeVariables": {"cScale0": "#FF0000", "cScale1": "#00FF00"}} }%%
    ```

    Radar charts support the color scales `cScale${i}` where `i` is a number from `0` to the theme's maximum number of colors in its color scale. Usually, the maximum number of colors is `12`.

    | Property   | Description                    |
    | ---------- | ------------------------------ |
    | fontSize   | Font size of the title         |
    | titleColor | Color of the title             |
    | cScale${i} | Color scale for the i-th curve |

    ### Radar Style Options

    ```note
    Specific variables for radar resides inside the `radar` key. To set the radar style options, use this syntax.
    %%{init: {"themeVariables": {"radar": {"axisColor": "#FF0000"}} } }%%
    ```

    | Property             | Description                  | Default Value |
    | -------------------- | ---------------------------- | ------------- |
    | axisColor            | Color of the axis lines      | `black`       |
    | axisStrokeWidth      | Width of the axis lines      | `1`           |
    | axisLabelFontSize    | Font size of the axis labels | `12px`        |
    | curveOpacity         | Opacity of the curves        | `0.7`         |
    | curveStrokeWidth     | Width of the curves          | `2`           |
    | graticuleColor       | Color of the graticule       | `black`       |
    | graticuleOpacity     | Opacity of the graticule     | `0.5`         |
    | graticuleStrokeWidth | Width of the graticule       | `1`           |
    | legendBoxSize        | Size of the legend box       | `10`          |
    | legendFontSize       | Font size of the legend      | `14px`        |

    ## Example on config and theme

    ```mermaid-example
    ---
    config:
    radar:
        axisScaleFactor: 0.25
        curveTension: 0.1
    theme: base
    themeVariables:
        cScale0: "#FF0000"
        cScale1: "#00FF00"
        cScale2: "#0000FF"
        radar:
        curveOpacity: 0
    ---
    radar-beta
    axis A, B, C, D, E
    curve c1{1,2,3,4,5}
    curve c2{5,4,3,2,1}
    curve c3{3,3,3,3,3}
    ```
    """

def xy_chart(type: str):
    prefix = prompt_prefix(type)
    return prefix + """
    > In the context of mermaid-js, the XY chart is a comprehensive charting module that encompasses various types of charts that utilize both x-axis and y-axis for data representation. Presently, it includes two fundamental chart types: the bar chart and the line chart. These charts are designed to visually display and analyze data that involve two numerical variables.

    > It's important to note that while the current implementation of mermaid-js includes these two chart types, the framework is designed to be dynamic and adaptable. Therefore, it has the capacity for expansion and the inclusion of additional chart types in the future. This means that users can expect an evolving suite of charting options within the XY chart module, catering to various data visualization needs as new chart types are introduced over time.

    ## Example

    ```mermaid-example
    xychart-beta
        title "Sales Revenue"
        x-axis [jan, feb, mar, apr, may, jun, jul, aug, sep, oct, nov, dec]
        y-axis "Revenue (in $)" 4000 --> 11000
        bar [5000, 6000, 7500, 8200, 9500, 10500, 11000, 10200, 9200, 8500, 7000, 6000]
        line [5000, 6000, 7500, 8200, 9500, 10500, 11000, 10200, 9200, 8500, 7000, 6000]
    ```

    ## Syntax

    ```note
    All text values that contain only one word can be written without `"`. If a text value has many words in it, specifically if it contains spaces, enclose the value in `"`
    ```

    ### Orientations

    The chart can be drawn horizontal or vertical, default value is vertical.

    ```
    xychart-beta horizontal
    ...
    ```

    ### Title

    The title is a short description of the chart and it will always render on top of the chart.

    #### Example

    ```
    xychart-beta
        title "This is a simple example"
        ...
    ```

    ```note
    If the title is a single word one no need to use `"`, but if it has space `"` is needed
    ```

    ### x-axis

    The x-axis primarily serves as a categorical value, although it can also function as a numeric range value when needed.

    #### Example

    1. `x-axis title min --> max` x-axis will function as numeric with the given range
    2. `x-axis "title with space" [cat1, "cat2 with space", cat3]` x-axis if categorical, categories are text type

    ### y-axis

    The y-axis is employed to represent numerical range values, it cannot have categorical values.

    #### Example

    1. `y-axis title min --> max`
    2. `y-axis title` it will only add the title, the range will be auto generated from data.

    ```note
    Both x and y axis are optional if not provided we will try to create the range
    ```

    ### Line chart

    A line chart offers the capability to graphically depict lines.

    #### Example

    1. `line [2.3, 45, .98, -3.4]` it can have all valid numeric values.

    ### Bar chart

    A bar chart offers the capability to graphically depict bars.

    #### Example

    1. `bar [2.3, 45, .98, -3.4]` it can have all valid numeric values.

    #### Simplest example

    The only two things required are the chart name (`xychart-beta`) and one data set. So you will be able to draw a chart with a simple config like

    ```
    xychart-beta
        line [+1.3, .6, 2.4, -.34]
    ```

    ## Chart Configurations

    | Parameter                | Description                                    | Default value |
    | ------------------------ | ---------------------------------------------- | :-----------: |
    | width                    | Width of the chart                             |      700      |
    | height                   | Height of the chart                            |      500      |
    | titlePadding             | Top and Bottom padding of the title            |      10       |
    | titleFontSize            | Title font size                                |      20       |
    | showTitle                | Title to be shown or not                       |     true      |
    | xAxis                    | xAxis configuration                            |  AxisConfig   |
    | yAxis                    | yAxis configuration                            |  AxisConfig   |
    | chartOrientation         | 'vertical' or 'horizontal'                     |  'vertical'   |
    | plotReservedSpacePercent | Minimum space plots will take inside the chart |      50       |

    ### AxisConfig

    | Parameter     | Description                          | Default value |
    | ------------- | ------------------------------------ | :-----------: |
    | showLabel     | Show axis labels or tick values      |     true      |
    | labelFontSize | Font size of the label to be drawn   |      14       |
    | labelPadding  | Top and Bottom padding of the label  |       5       |
    | showTitle     | Axis title to be shown or not        |     true      |
    | titleFontSize | Axis title font size                 |      16       |
    | titlePadding  | Top and Bottom padding of Axis title |       5       |
    | showTick      | Tick to be shown or not              |     true      |
    | tickLength    | How long the tick will be            |       5       |
    | tickWidth     | How width the tick will be           |       2       |
    | showAxisLine  | Axis line to be shown or not         |     true      |
    | axisLineWidth | Thickness of the axis line           |       2       |

    ## Chart Theme Variables

    ```note
    Themes for xychart resides inside xychart attribute so to set the variables use this syntax
    %%{init: { "themeVariables": {"xyChart": {"titleColor": "#ff0000"} } }}%%
    ```

    | Parameter        | Description                                               |
    | ---------------- | --------------------------------------------------------- |
    | backgroundColor  | Background color of the whole chart                       |
    | titleColor       | Color of the Title text                                   |
    | xAxisLabelColor  | Color of the x-axis labels                                |
    | xAxisTitleColor  | Color of the x-axis title                                 |
    | xAxisTickColor   | Color of the x-axis tick                                  |
    | xAxisLineColor   | Color of the x-axis line                                  |
    | yAxisLabelColor  | Color of the y-axis labels                                |
    | yAxisTitleColor  | Color of the y-axis title                                 |
    | yAxisTickColor   | Color of the y-axis tick                                  |
    | yAxisLineColor   | Color of the y-axis line                                  |
    | plotColorPalette | String of colors separated by comma e.g. "#f3456, #43445" |

    ## Example on config and theme

    ```mermaid-example
    ---
    config:
        xyChart:
            width: 900
            height: 600
        themeVariables:
            xyChart:
                titleColor: "#ff0000"
    ---
    xychart-beta
        title "Sales Revenue"
        x-axis [jan, feb, mar, apr, may, jun, jul, aug, sep, oct, nov, dec]
        y-axis "Revenue (in $)" 4000 --> 11000
        bar [5000, 6000, 7500, 8200, 9500, 10500, 11000, 10200, 9200, 8500, 7000, 6000]
        line [5000, 6000, 7500, 8200, 9500, 10500, 11000, 10200, 9200, 8500, 7000, 6000]
    ```
    """
# region Helper


def get_diagram_prompt(type_name: str):
    """
    Creates a diagram based on the specified type name.

    Args:
        type_name: A string representing the type of diagram to create.

    Returns:
        The generated diagram content.
    """
    # Dictionary mapping type names to their respective functions
    diagram_functions = {
        'architecture': architecture,
        "block_diagram": block_diagram,
        'c4_diagram': c4_diagram,
        "class_diagram": class_diagram,
        "entity_relationship_diagram": er_diagram,
        "flowchart": flowchart,
        "gantt": gantt,
        "git_graph": git_graph,
        'kanban': kanban,
        "mindmaps": mindmaps,
        "packet": packet,
        "pie_chart": pie_chart,
        "quadrant_chart": quadrant_chart,
        "radar": radar,
        "requirement_diagram": requirement_diagram,
        "sankey": sankey,
        "sequence_diagram": sequence,
        "state_diagram": state_diagram,
        "timeline": timeline,
        "user_journey": user_journey,
        "xy_chart": xy_chart,
        "zenuml": zenuml,
    }

    print("Check if the requested type exists in our mapping")
    print(f"Requested type: {type_name}")
    print(f"Available types: {list(diagram_functions.keys())}")
    if type_name in diagram_functions:
        print("Call the appropriate function with the type_name parameter")
        return diagram_functions[type_name](type_name)
    else:
        print("Return an error message or raise an exception for unsupported types")
        raise ValueError(f"Unsupported diagram type: {type_name}")
