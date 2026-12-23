import re

from flask import Flask, abort, render_template_string


app = Flask(__name__)

TOPICS = [
    {
        "slug": "testing-foundations",
        "title": "Software testing foundations",
        "category": "Testing Foundations",
        "summary": "Learn what testing is for and how it supports software quality.",
        "learn": [
            "Explain the purpose of testing and the difference between testing and debugging.",
            "Identify risks and choose checks that provide useful feedback.",
            "Describe how testing fits into a software development lifecycle.",
        ],
        "exercise": "Pick an app you use and list three risks you would test before its next release.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "test-design",
        "title": "Test design techniques",
        "category": "Testing Foundations",
        "summary": "Design useful cases with boundaries, equivalence groups, and decision tables.",
        "learn": [
            "Group inputs into equivalence classes.",
            "Check boundary values where defects are common.",
            "Use decision tables to cover combinations of rules.",
        ],
        "exercise": "Design test cases for a form that accepts ages from 18 through 65.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "bug-reporting",
        "title": "Writing effective bug reports",
        "category": "Testing Foundations",
        "summary": "Make defects easy for teammates to reproduce and understand.",
        "learn": [
            "Write concise steps to reproduce an issue.",
            "Separate expected behavior from actual behavior.",
            "Include evidence and user impact without guessing at the cause.",
        ],
        "exercise": "Write a report for a sign-in button that stays disabled after valid details are entered.",
        "resource": "Atlassian bug reporting guide",
        "url": "https://www.atlassian.com/agile/software-development/bug-reporting",
    },
    {
        "slug": "python",
        "title": "Python fundamentals",
        "category": "Programming",
        "summary": "Start programming with variables, conditions, loops, and functions.",
        "learn": [
            "Use strings, numbers, lists, and dictionaries.",
            "Control program flow with conditions and loops.",
            "Break a task into small reusable functions.",
        ],
        "exercise": "Write a function that checks whether a value is inside an allowed range.",
        "resource": "The Python Tutorial",
        "url": "https://docs.python.org/3/tutorial/",
    },
    {
        "slug": "web-development",
        "title": "HTML, CSS, and JavaScript",
        "category": "Web Development",
        "summary": "Learn the building blocks of web pages and browser interactions.",
        "learn": [
            "Structure content with semantic HTML.",
            "Style a responsive page with CSS.",
            "Use JavaScript to respond to user actions.",
        ],
        "exercise": "Build a page with a form and a button that displays a confirmation message.",
        "resource": "MDN Learn web development",
        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development",
    },
    {
        "slug": "automation-principles",
        "title": "Test automation principles",
        "category": "Automation",
        "summary": "Choose the right checks to automate and keep them maintainable.",
        "learn": [
            "Choose repeatable checks that benefit from automation.",
            "Keep test setup and data independent.",
            "Use clear assertions and resilient selectors.",
        ],
        "exercise": "Describe the setup, action, and expected result for a repetitive manual check.",
        "resource": "The Practical Test Pyramid",
        "url": "https://martinfowler.com/articles/practical-test-pyramid.html",
    },
    {
        "slug": "robot-framework",
        "title": "Robot Framework",
        "category": "Automation",
        "summary": "Write readable keyword-driven tests and organize reusable actions.",
        "learn": [
            "Understand suites, test cases, keywords, and variables.",
            "Use libraries to interact with applications.",
            "Read test reports to investigate failures.",
        ],
        "exercise": "Create a test with a setup keyword, two actions, and one verification.",
        "resource": "Robot Framework User Guide",
        "url": "https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html",
    },
    {
        "slug": "selenium",
        "title": "Browser automation with Selenium",
        "category": "Automation",
        "summary": "Control a browser and verify web application behavior.",
        "learn": [
            "Locate page elements using stable selectors.",
            "Wait for page states instead of relying only on fixed delays.",
            "Organize browser checks for repeatable runs.",
        ],
        "exercise": "Automate a sign-in form and verify a heading appears after success.",
        "resource": "Selenium documentation",
        "url": "https://www.selenium.dev/documentation/",
    },
    {
        "slug": "playwright",
        "title": "Browser automation with Playwright",
        "category": "Automation",
        "summary": "Build browser tests with accessible locators and automatic waiting.",
        "learn": [
            "Find elements by role, label, and visible text.",
            "Use assertions that wait for the expected state.",
            "Run tests across browser engines.",
        ],
        "exercise": "Test a form submission and check that its confirmation appears.",
        "resource": "Playwright for Python",
        "url": "https://playwright.dev/python/",
    },
    {
        "slug": "api-testing",
        "title": "API testing",
        "category": "API Testing",
        "summary": "Check requests and responses, including status codes and error cases.",
        "learn": [
            "Recognize common HTTP methods and status codes.",
            "Validate response structure and important values.",
            "Test invalid data as well as successful requests.",
        ],
        "exercise": "Send a GET request to a practice API and check its status and one response field.",
        "resource": "Postman: Send your first API request",
        "url": "https://learning.postman.com/docs/getting-started/first-steps/sending-the-first-request/",
    },
    {
        "slug": "git",
        "title": "Git and GitHub basics",
        "category": "Tools & Delivery",
        "summary": "Track changes, work on branches, and share code for review.",
        "learn": [
            "Create commits that describe focused changes.",
            "Use branches to isolate work.",
            "Understand pull requests and code review.",
        ],
        "exercise": "Create a branch, change a file, commit it, and inspect the diff.",
        "resource": "Pro Git book",
        "url": "https://git-scm.com/book/en/v2",
    },
    {
        "slug": "ci-cd",
        "title": "CI/CD and automated checks",
        "category": "Tools & Delivery",
        "summary": "Run builds and tests automatically to get feedback on changes.",
        "learn": [
            "Describe the purpose of continuous integration.",
            "Choose checks to run on a pull request.",
            "Find the failed step in a workflow run.",
        ],
        "exercise": "Sketch a workflow that installs dependencies and runs tests on each pull request.",
        "resource": "GitHub Actions documentation",
        "url": "https://docs.github.com/en/actions",
    },
    {
        "slug": "sql",
        "title": "SQL and database testing",
        "category": "Data",
        "summary": "Query stored data and verify that application changes persist correctly.",
        "learn": [
            "Read basic SELECT queries and filters.",
            "Check records created or updated by an application action.",
            "Consider data integrity and cleanup in test scenarios.",
        ],
        "exercise": "Write a query that finds records with a chosen status.",
        "resource": "SQLite documentation",
        "url": "https://www.sqlite.org/docs.html",
    },
    {
        "slug": "testing-lifecycle",
        "title": "Software testing lifecycle",
        "category": "Testing Foundations",
        "summary": "Follow testing from planning and analysis through execution and closure.",
        "learn": [
            "Identify common testing activities and their outputs.",
            "Understand how test activities adapt to a project.",
            "Connect testing work to development milestones.",
        ],
        "exercise": "Map the testing activities for a small feature from requirement to release.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "test-levels",
        "title": "Test levels",
        "category": "Testing Foundations",
        "summary": "Learn unit, integration, system, and acceptance testing and what each detects.",
        "learn": [
            "Distinguish test levels by scope and test object.",
            "Identify typical defects found at each level.",
            "Choose a suitable level for a requirement.",
        ],
        "exercise": "Classify five checks for an online shop by test level.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "test-types",
        "title": "Functional and non-functional test types",
        "category": "Testing Foundations",
        "summary": "Understand feature behavior checks and quality-attribute checks.",
        "learn": [
            "Tell functional requirements from quality requirements.",
            "Match test types to the risks they address.",
            "Combine test types for a feature without duplicating effort.",
        ],
        "exercise": "Write one functional and two non-functional checks for a search page.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "static-testing",
        "title": "Static testing and reviews",
        "category": "Testing Foundations",
        "summary": "Find defects in requirements, designs, and code without executing the software.",
        "learn": [
            "Explain how reviews and static analysis provide early feedback.",
            "Recognize review roles and useful review practices.",
            "Choose work products that benefit from static testing.",
        ],
        "exercise": "Review a short requirement and mark ambiguous or untestable wording.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "test-planning",
        "title": "Test planning and strategy",
        "category": "Testing Practice",
        "summary": "Set test objectives, scope, approach, responsibilities, and completion criteria.",
        "learn": [
            "Define scope and measurable test objectives.",
            "Plan people, environments, tools, and schedule.",
            "Set entry, exit, and suspension criteria.",
        ],
        "exercise": "Draft a one-page test approach for a new checkout feature.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "risk-based-testing",
        "title": "Risk-based testing",
        "category": "Testing Practice",
        "summary": "Prioritize testing effort using likelihood, impact, and product risk.",
        "learn": [
            "Identify product risks from features and usage.",
            "Estimate risk to help prioritize test depth.",
            "Revisit priorities when project information changes.",
        ],
        "exercise": "Rank three payment-flow risks and explain which tests you would run first.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "test-case-design",
        "title": "Test cases, checklists, and traceability",
        "category": "Testing Practice",
        "summary": "Turn requirements into clear checks and connect results back to coverage.",
        "learn": [
            "Write test cases with setup, actions, and observable results.",
            "Use checklists where flexible coverage is more useful.",
            "Link requirements to tests and outcomes.",
        ],
        "exercise": "Create a small requirements-to-tests table for a password reset feature.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "test-execution",
        "title": "Test execution and evidence",
        "category": "Testing Practice",
        "summary": "Run tests consistently, record results, and preserve useful evidence.",
        "learn": [
            "Prepare and verify the test environment before execution.",
            "Record actual results against expected results.",
            "Capture evidence that helps investigation and retesting.",
        ],
        "exercise": "Run a three-step scenario and write a concise execution record.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "defect-management",
        "title": "Defect lifecycle and triage",
        "category": "Testing Practice",
        "summary": "Track defects from discovery through investigation, fixing, and closure.",
        "learn": [
            "Describe common defect states and transitions.",
            "Separate severity from priority.",
            "Prepare useful information for defect triage.",
        ],
        "exercise": "Assign severity and priority to three sample defects and explain the difference.",
        "resource": "Atlassian bug reporting guide",
        "url": "https://www.atlassian.com/agile/software-development/bug-reporting",
    },
    {
        "slug": "regression-smoke-sanity",
        "title": "Smoke, sanity, and regression testing",
        "category": "Testing Practice",
        "summary": "Choose quick build checks and broader regression checks for each change.",
        "learn": [
            "Explain the purpose of smoke and sanity checks.",
            "Select regression coverage based on change impact.",
            "Keep a small, fast confidence suite.",
        ],
        "exercise": "Choose a smoke suite and regression areas for a minor shopping-cart change.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "exploratory-testing",
        "title": "Exploratory and session-based testing",
        "category": "Testing Practice",
        "summary": "Learn, design, and execute tests together while investigating a product.",
        "learn": [
            "Use a charter to focus an exploratory session.",
            "Record observations, questions, and coverage as you test.",
            "Adapt the next test based on what you discover.",
        ],
        "exercise": "Explore a settings page for 15 minutes and summarize risks and findings.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "agile-testing",
        "title": "Agile testing and shift-left quality",
        "category": "Testing Practice",
        "summary": "Build quality feedback into collaboration and delivery throughout a sprint.",
        "learn": [
            "Collaborate on acceptance criteria before implementation.",
            "Use small feedback loops across the team.",
            "Apply shift-left practices without treating testing as one person's job.",
        ],
        "exercise": "Rewrite a feature request as a story with testable acceptance criteria.",
        "resource": "Atlassian Agile Coach",
        "url": "https://www.atlassian.com/agile",
    },
    {
        "slug": "acceptance-testing",
        "title": "Acceptance testing and UAT",
        "category": "Testing Practice",
        "summary": "Confirm a solution meets user needs and agreed acceptance criteria.",
        "learn": [
            "Distinguish acceptance testing from other test levels.",
            "Build scenarios around real user workflows.",
            "Capture decisions and outstanding risks before release.",
        ],
        "exercise": "Write acceptance scenarios for a user changing a delivery address.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "test-environments-data",
        "title": "Test environments and test data",
        "category": "Testing Practice",
        "summary": "Prepare reliable environments and representative, safe test data.",
        "learn": [
            "Identify environment dependencies and configuration differences.",
            "Select data that covers normal, boundary, and invalid cases.",
            "Protect sensitive data and clean up test state.",
        ],
        "exercise": "Plan test data for a user registration flow, including duplicate and invalid inputs.",
        "resource": "OWASP Testing Guide",
        "url": "https://owasp.org/www-project-web-security-testing-guide/",
    },
    {
        "slug": "test-metrics",
        "title": "Test metrics and reporting",
        "category": "Testing Practice",
        "summary": "Report test progress and product risk without relying on misleading numbers.",
        "learn": [
            "Choose metrics that answer a stakeholder question.",
            "Interpret coverage and defect trends in context.",
            "Communicate remaining uncertainty and release risk.",
        ],
        "exercise": "Write a short release test summary using pass results, open defects, and known gaps.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "non-functional-testing",
        "title": "Non-functional testing overview",
        "category": "Non-Functional Testing",
        "summary": "Evaluate qualities such as performance, security, usability, and reliability.",
        "learn": [
            "Identify quality attributes important to users and operators.",
            "Turn quality requirements into observable checks.",
            "Prioritize non-functional risks early in design.",
        ],
        "exercise": "List measurable quality expectations for an online banking dashboard.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
    {
        "slug": "performance-testing",
        "title": "Performance, load, and stress testing",
        "category": "Non-Functional Testing",
        "summary": "Measure response time, throughput, and behavior under different workloads.",
        "learn": [
            "Distinguish load, stress, and endurance testing goals.",
            "Define workload and performance thresholds.",
            "Interpret results and look for bottlenecks.",
        ],
        "exercise": "Describe a realistic peak-hour workload and two response-time targets.",
        "resource": "Grafana k6 load testing guides",
        "url": "https://grafana.com/docs/k6/latest/testing-guides/load-testing/",
    },
    {
        "slug": "security-testing",
        "title": "Security testing fundamentals",
        "category": "Non-Functional Testing",
        "summary": "Use authorized, defensive checks to find common application security weaknesses.",
        "learn": [
            "Identify assets, trust boundaries, and likely abuse cases.",
            "Check authentication, authorization, input handling, and error exposure.",
            "Use a defined scope and safe test environment.",
        ],
        "exercise": "Create a defensive checklist for access control on a profile page.",
        "resource": "OWASP Web Security Testing Guide",
        "url": "https://owasp.org/www-project-web-security-testing-guide/",
    },
    {
        "slug": "usability-testing",
        "title": "Usability testing",
        "category": "Non-Functional Testing",
        "summary": "Observe whether people can complete tasks clearly and efficiently.",
        "learn": [
            "Create realistic usability tasks without leading participants.",
            "Observe confusion and task completion rather than guessing.",
            "Summarize findings by impact and frequency.",
        ],
        "exercise": "Ask a user to find and update a setting, then note where they hesitate.",
        "resource": "Nielsen Norman Group usability testing",
        "url": "https://www.nngroup.com/articles/usability-testing-101/",
    },
    {
        "slug": "accessibility-testing",
        "title": "Accessibility testing",
        "category": "Non-Functional Testing",
        "summary": "Check that people with different abilities can use and understand an interface.",
        "learn": [
            "Check keyboard access, focus order, and visible focus.",
            "Review labels, headings, contrast, and alternative text.",
            "Combine automated checks with manual assistive-technology testing.",
        ],
        "exercise": "Test a sign-in form using only the keyboard and record any blockers.",
        "resource": "W3C Introduction to Web Accessibility",
        "url": "https://www.w3.org/WAI/fundamentals/accessibility-intro/",
    },
    {
        "slug": "compatibility-testing",
        "title": "Compatibility and cross-browser testing",
        "category": "Non-Functional Testing",
        "summary": "Check behavior across browsers, devices, screen sizes, and configurations.",
        "learn": [
            "Choose a representative browser and device matrix.",
            "Check layout, input behavior, and important user journeys.",
            "Prioritize combinations using usage and risk data.",
        ],
        "exercise": "Build a small browser matrix for a responsive sign-up page.",
        "resource": "MDN cross-browser testing",
        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Testing",
    },
    {
        "slug": "mobile-testing",
        "title": "Mobile application testing",
        "category": "Specialized Testing",
        "summary": "Test mobile flows across devices, operating systems, networks, and app states.",
        "learn": [
            "Check install, upgrade, permissions, and lifecycle behavior.",
            "Test interruptions, connectivity changes, and orientation changes.",
            "Select devices and OS versions based on audience and risk.",
        ],
        "exercise": "Plan tests for a mobile sign-in flow that may be interrupted by a phone call.",
        "resource": "Android testing documentation",
        "url": "https://developer.android.com/training/testing",
    },
    {
        "slug": "reliability-recovery-testing",
        "title": "Reliability and recovery testing",
        "category": "Non-Functional Testing",
        "summary": "Check how a system behaves during failures and how well it recovers.",
        "learn": [
            "Identify failure modes and recovery expectations.",
            "Test retries, timeouts, backup, and restoration behavior.",
            "Verify that recovery does not corrupt or lose important data.",
        ],
        "exercise": "Describe safe recovery checks for a service that temporarily loses database access.",
        "resource": "Google SRE book",
        "url": "https://sre.google/sre-book/handling-overload/",
    },
    {
        "slug": "localization-testing",
        "title": "Localization and internationalization testing",
        "category": "Specialized Testing",
        "summary": "Check that software works for different languages, regions, and cultural formats.",
        "learn": [
            "Check translated content, date formats, numbers, and currencies.",
            "Look for layout expansion and text truncation.",
            "Verify locale-sensitive sorting, input, and directionality.",
        ],
        "exercise": "Review a checkout page for locale-specific currency and address assumptions.",
        "resource": "W3C Internationalization",
        "url": "https://www.w3.org/International/",
    },
    {
        "slug": "installation-upgrade-testing",
        "title": "Installation, upgrade, and deployment testing",
        "category": "Specialized Testing",
        "summary": "Verify software installs, upgrades, rolls back, and starts correctly.",
        "learn": [
            "Check clean installation and supported upgrade paths.",
            "Verify configuration and data are preserved as expected.",
            "Test rollback and post-deployment health checks.",
        ],
        "exercise": "Write a checklist for upgrading a service while preserving user settings.",
        "resource": "ISTQB Foundation Level",
        "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
    },
]

IMAGE_TOPIC_GROUPS = {
    "Python": [
        "Python",
        "Selenium Python",
        "Django",
        "Flask",
        "NumPy",
        "Tkinter",
        "PyTorch",
        "Pygame",
        "SciPy",
        "Pandas",
        "OpenCV",
        "Matplotlib",
        "Openpyxl",
        "Kivy",
        "Jupyter",
        "Python CGI Programming",
    ],
    "Java": [
        "Java",
        "Servlet",
        "JSP",
        "Spring Boot",
        "Spring Framework",
        "Hibernate",
        "Java Web Services",
        "Spring Cloud",
        "Java Swing",
        "JavaFX",
        "Apache POI",
        "JSF",
        "JSTL",
        "Java Mail",
        "Java I/O",
        "Java AWT",
        "Java Date",
        "Java 9",
        "Java 8",
        "Java Additional Topics",
    ],
    "PHP": [
        "PHP",
        "Framework7",
        "Laravel",
        "WordPress",
        "CodeIgniter",
        "Magento 2",
        "Joomla",
        "Phalcon",
        "Yii",
    ],
    "Software Testing": [
        "Software Testing",
        "Agile",
        "JIRA",
        "Bugzilla",
        "ETL",
        "JMeter",
        "QA",
        "TestNG",
        "Automation Anywhere",
        "UiPath",
        "Selenium Python",
        "Postman",
        "JUnit",
        "SoapUI",
        "RPA",
        "Manual Testing",
        "Cucumber",
        "Appium",
        "Mobile Testing",
    ],
    ".NET Framework": [
        ".Net",
        "C#",
        "ASP.NET",
        "ADO.NET",
        "WPF",
        "SSRS",
        "SSIS",
        "Web API",
        "LINQ",
        "SharePoint",
        "F#",
        "VB.NET",
    ],
    "B.Tech/MCA": [
        "DBMS",
        "Data Structures",
        "DAA",
        "Operating System",
        "Computer Network",
        "Compiler Design",
        "Computer Organization",
        "Discrete Mathematics",
        "Ethical Hacking",
        "Computer Graphics",
        "Software Engineering",
        "C Programming",
        "C++",
        "Java",
        ".Net",
        "Python",
        "Programs",
        "Control System",
        "Data Mining",
        "Data Warehouse",
    ],
    "Trending Technology": [
        "Angular 8",
        "ReactJS",
        "React Native",
        "Artificial Intelligence",
        "AWS",
        "Selenium",
        "Cloud Computing",
        "Hadoop",
        "Data Science",
        "Angular 7",
        "Git",
        "Machine Learning",
        "Azure",
        "Google Cloud",
        "AngularJS",
        "Node.js",
        "Power BI",
        "Go Lang",
        "TypeScript",
        "GitHub",
        "Flutter",
    ],
    "Web Technology": [
        "HTML",
        "CSS",
        "JavaScript",
        "JQuery",
        "JQuery UI",
        "XML",
        "JSON",
        "Bootstrap",
        "AngularJS",
        "Node.js",
        "Express.js",
        "Backbone",
        "Sass",
        "Less",
        "XSLT",
        "XPath",
        "XQuery",
        "XHTML",
        "Pure.CSS",
        "Materialize",
        "HTTP",
        "DHTML",
    ],
    "Database": [
        "SQL",
        "PL/SQL",
        "MySQL",
        "MongoDB",
        "PostgreSQL",
        "SQL Server",
        "Oracle",
        "Cassandra",
        "SQLite",
        "Neo4j",
        "CouchDB",
        "MariaDB",
        "DB2",
        "PouchDB",
        "Redis",
    ],
    "Cloud Computing": [
        "AWS",
        "Cloud Computing",
        "Azure",
        "Salesforce",
        "Google Cloud",
    ],
    "Big Data Technologies": [
        "Splunk",
        "Hadoop",
        "Data Mining",
        "MongoDB",
        "Cassandra",
        "Spark",
        "Hive",
        "Tableau",
        "TensorFlow",
        "Kafka",
        "Kubernetes",
        "Elasticsearch",
    ],
    "Important Tutorials": [
        "ChatGPT",
        "R Programming",
        "DevOps",
        "Aptitude",
        "Reasoning",
        "Verbal Ability",
        "Jenkins",
        "Excel",
        "Android",
        "Computer",
        "Linux",
        "Docker",
        "Kotlin",
        "Tableau",
        "Math",
        "Dart",
        "Photoshop",
        "PySpark",
    ],
}

CATEGORY_RESOURCES = {
    "Python": ("Python documentation", "https://docs.python.org/3/"),
    "Java": ("Java learning resources", "https://dev.java/learn/"),
    "PHP": ("PHP Manual", "https://www.php.net/manual/en/"),
    "Software Testing": (
        "ISTQB Foundation Level",
        "https://www.istqb.org/certifications/certified-tester-foundation-level",
    ),
    ".NET Framework": ("Microsoft .NET documentation", "https://learn.microsoft.com/en-us/dotnet/"),
    "B.Tech/MCA": ("NPTEL course library", "https://nptel.ac.in/courses"),
    "Web Technology": (
        "MDN Learn web development",
        "https://developer.mozilla.org/en-US/docs/Learn_web_development",
    ),
    "Database": ("Database documentation", "https://www.postgresql.org/docs/current/"),
    "Cloud Computing": ("Cloud training resources", "https://aws.amazon.com/training/"),
    "Big Data Technologies": ("Apache Spark documentation", "https://spark.apache.org/docs/latest/"),
}


def create_image_topic(category, title):
    slug_part = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    category_slug = re.sub(r"[^a-z0-9]+", "-", category.lower()).strip("-")
    resource = CATEGORY_RESOURCES.get(category)

    return {
        "slug": f"image-{category_slug}-{slug_part}",
        "title": title,
        "category": category,
        "summary": f"Explore the fundamentals and practical uses of {title}.",
        "learn": [
            f"Understand core concepts and vocabulary related to {title}.",
            f"Recognize common uses of {title} in {category}.",
            "Practice a beginner-friendly task and review the result.",
        ],
        "exercise": f"Complete a small beginner exercise using {title} and record what you learned.",
        "resource": resource[0] if resource else None,
        "url": resource[1] if resource else None,
    }


TOPICS.extend(
    create_image_topic(category, title)
    for category, titles in IMAGE_TOPIC_GROUPS.items()
    for title in titles
)

IMAGE_CATEGORIES = list(IMAGE_TOPIC_GROUPS)
CATEGORIES = IMAGE_CATEGORIES + sorted(
    {topic["category"] for topic in TOPICS} - set(IMAGE_CATEGORIES)
)
TOPICS_BY_SLUG = {topic["slug"]: topic for topic in TOPICS}

PAGE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="Practical learning guides for software testing and development.">
    <title>{% if topic %}{{ topic.title }} | {% endif %}Learning Hub</title>
    <style>
        :root { font-family: Arial, sans-serif; color: #172033; background: #f5f6fb; }
        * { box-sizing: border-box; }
        body { margin: 0; line-height: 1.6; }
        header { padding: 18px max(24px, calc((100% - 1080px) / 2)); background: white; border-bottom: 1px solid #e3e6ee; }
        .brand { display: inline-flex; align-items: center; gap: 10px; color: #6045d8; font-weight: bold; text-decoration: none; }
        .brand-logo { width: 38px; height: 38px; flex: none; }
        main, footer { width: min(1080px, calc(100% - 40px)); margin: auto; }
        .hero { margin: 38px 0 30px; padding: 46px; border-radius: 18px; background: #151d34; color: white; }
        .hero p { color: #d3d8e5; }
        h1, h2, h3 { line-height: 1.2; }
        h1 { margin: 0 0 12px; font-size: clamp(32px, 5vw, 48px); }
        .accent { color: #a9f0cf; }
        .topic-controls { display: grid; grid-template-columns: minmax(0, 1fr) minmax(220px, 280px); gap: 12px; margin: 18px 0 24px; }
        .search, .category-select { width: 100%; min-width: 0; min-height: 48px; padding: 12px 15px; border: 1px solid #dfe3ed; border-radius: 9px; background: white; color: #172033; font: inherit; font-size: 15px; }
        .search:focus, .category-select:focus { border-color: #6045d8; outline: 3px solid #6045d833; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(245px, 1fr)); gap: 16px; }
        .card, .panel { padding: 20px; border: 1px solid #e3e6ee; border-radius: 12px; background: white; }
        .card { color: inherit; text-decoration: none; transition: transform .15s, box-shadow .15s; }
        .card:hover { transform: translateY(-2px); box-shadow: 0 10px 24px #17203312; }
        .category { color: #6045d8; font-size: 12px; font-weight: bold; text-transform: uppercase; }
        .card h2 { margin: 8px 0; font-size: 19px; }
        .card p, .muted { color: #657086; }
        .detail { max-width: 760px; margin: 42px auto; }
        .detail h1 { margin-top: 12px; color: #172033; }
        .detail ul { padding-left: 22px; }
        .detail li { margin: 10px 0; }
        .panel { margin: 18px 0; }
        .resource { display: inline-block; margin-top: 8px; color: #6045d8; font-weight: bold; }
        .back { display: inline-block; margin: 26px 0 0; color: #6045d8; font-weight: bold; text-decoration: none; }
        footer { padding: 35px 0; color: #657086; font-size: 13px; }
        [hidden] { display: none !important; }
        @media (max-width: 560px) {
            .hero { padding: 30px 24px; }
            .topic-controls { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <header>
        <a class="brand" href="/" aria-label="Learning Hub home">
            <svg class="brand-logo" viewBox="0 0 40 40" aria-hidden="true" focusable="false">
                <rect x="1" y="1" width="38" height="38" rx="11" fill="#6045d8"/>
                <path d="M11 12h17M11 18h11" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/>
                <path d="m11 27 4 4 10-10" fill="none" stroke="#a9f0cf" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
            <span>Learning Hub</span>
        </a>
    </header>
    <main>
    {% if topic %}
        <article class="detail">
            <a class="back" href="/">← All learning topics</a>
            <p class="category">{{ topic.category }}</p>
            <h1>{{ topic.title }}</h1>
            <p class="muted">{{ topic.summary }}</p>
            <section class="panel">
                <h2>What you will learn</h2>
                <ul>{% for item in topic.learn %}<li>{{ item }}</li>{% endfor %}</ul>
            </section>
            <section class="panel">
                <h2>Try it yourself</h2>
                <p>{{ topic.exercise }}</p>
            </section>
            <section class="panel">
                <h2>Keep learning</h2>
                {% if topic.resource and topic.url %}
                <a class="resource" href="{{ topic.url }}" target="_blank" rel="noopener noreferrer">{{ topic.resource }} ↗</a>
                {% endif %}
            </section>
        </article>
    {% else %}
        <section class="hero">
            <p class="accent">A PRACTICAL LEARNING LIBRARY</p>
            <h1>Build better software.<br><span class="accent">Test with confidence.</span></h1>
            <p>Explore software testing, programming, automation, and the tools developers use every day.</p>
            <p>{{ topics|length }} learning topics, each with outcomes, an exercise, and a trusted resource.</p>
        </section>
        <section aria-label="Learning topics">
            <h2>Find your next topic</h2>
            <div class="topic-controls">
                <label>
                    <span hidden>Search topics</span>
                    <input class="search" id="search" type="search" placeholder="Search testing, Python, automation..." autocomplete="off">
                </label>
                <label>
                    <span hidden>Filter topics by category</span>
                    <select class="category-select" id="category-filter" aria-label="Filter topics by category">
                        <option value="all">All topics</option>
                {% for category in categories %}
                        <option value="{{ category }}">{{ category }}</option>
                {% endfor %}
                    </select>
                </label>
            </div>
            <div class="grid" id="topics">
                {% for item in topics %}
                <a class="card" href="/topics/{{ item.slug }}" data-category="{{ item.category }}" data-search="{{ item.title }} {{ item.category }} {{ item.summary }}">
                    <span class="category">{{ item.category }}</span>
                    <h2>{{ item.title }}</h2>
                    <p>{{ item.summary }}</p>
                    <span class="resource">Open learning guide →</span>
                </a>
                {% endfor %}
            </div>
            <p class="muted" id="empty" hidden>No matching topics. Try another search.</p>
        </section>
    {% endif %}
    </main>
    <footer>Learn a little. Build something. Test what matters.</footer>
    <script>
        const search = document.querySelector("#search");
        const categoryFilter = document.querySelector("#category-filter");
        const cards = document.querySelectorAll(".card");
        const empty = document.querySelector("#empty");
        if (search && categoryFilter) {
            function update() {
                let visible = 0;
                cards.forEach((card) => {
                    const matches = (categoryFilter.value === "all" || card.dataset.category === categoryFilter.value)
                        && card.dataset.search.toLowerCase().includes(search.value.trim().toLowerCase());
                    card.hidden = !matches;
                    if (matches) visible += 1;
                });
                empty.hidden = visible > 0;
            }
            search.addEventListener("input", update);
            categoryFilter.addEventListener("change", update);
        }
    </script>
</body>
</html>
"""


@app.get("/")
def home():
    return render_template_string(PAGE, topic=None, topics=TOPICS, categories=CATEGORIES)


@app.get("/topics/<slug>")
def topic_page(slug):
    topic = TOPICS_BY_SLUG.get(slug)
    if topic is None:
        abort(404)
    return render_template_string(PAGE, topic=topic, topics=TOPICS, categories=CATEGORIES)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
