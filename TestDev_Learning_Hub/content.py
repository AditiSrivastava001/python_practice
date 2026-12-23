TOPICS = [
    {
        "slug": "testing-foundations",
        "title": "Software testing foundations",
        "category": "Testing Foundations",
        "level": "Beginner",
        "duration": "30 min",
        "summary": "Learn why we test, what quality means, and how testing fits into development.",
        "outcomes": [
            "Explain the difference between testing and debugging.",
            "Describe how early feedback reduces delivery risk.",
            "Recognize the value of independent testing and clear evidence.",
        ],
        "exercise": "Choose a familiar app and list three risks a tester should investigate before release.",
        "resources": [
            {
                "title": "ISTQB Certified Tester Foundation Level",
                "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
            },
            {
                "title": "ISTQB Glossary",
                "url": "https://glossary.istqb.org/",
            },
        ],
    },
    {
        "slug": "test-design",
        "title": "Test design techniques",
        "category": "Testing Foundations",
        "level": "Beginner",
        "duration": "40 min",
        "summary": "Create useful test cases with boundary values, equivalence groups, and decision tables.",
        "outcomes": [
            "Partition input data into meaningful equivalence classes.",
            "Identify boundary values where defects often occur.",
            "Use a decision table to cover combinations of business rules.",
        ],
        "exercise": "Design tests for a form that accepts ages from 18 through 65, inclusive.",
        "resources": [
            {
                "title": "ISTQB Foundation Level syllabus",
                "url": "https://www.istqb.org/certifications/certified-tester-foundation-level",
            },
        ],
    },
    {
        "slug": "bug-reporting",
        "title": "Writing effective bug reports",
        "category": "Testing Foundations",
        "level": "Beginner",
        "duration": "20 min",
        "summary": "Report defects so another person can reproduce, understand, and prioritize them.",
        "outcomes": [
            "Write concise steps to reproduce.",
            "Separate expected behavior from actual behavior.",
            "Include evidence and impact without guessing at the cause.",
        ],
        "exercise": "Write a report for a sign-in button that stays disabled after valid details are entered.",
        "resources": [
            {
                "title": "Atlassian guide to bug reporting",
                "url": "https://www.atlassian.com/agile/software-development/bug-reporting",
            },
        ],
    },
    {
        "slug": "python-basics",
        "title": "Python fundamentals",
        "category": "Programming",
        "level": "Beginner",
        "duration": "60 min",
        "summary": "Start writing small programs with variables, conditions, loops, functions, and collections.",
        "outcomes": [
            "Work with strings, numbers, lists, and dictionaries.",
            "Use conditions and loops to control program flow.",
            "Break a task into reusable functions.",
        ],
        "exercise": "Write a function that checks whether a value is inside an allowed range and test its boundaries.",
        "resources": [
            {
                "title": "The Python Tutorial",
                "url": "https://docs.python.org/3/tutorial/",
            },
        ],
    },
    {
        "slug": "web-development",
        "title": "HTML, CSS, and JavaScript",
        "category": "Web Development",
        "level": "Beginner",
        "duration": "60 min",
        "summary": "Understand the building blocks of web pages and how browser interactions work.",
        "outcomes": [
            "Structure content with semantic HTML.",
            "Style a responsive page with CSS.",
            "Use JavaScript to respond to user actions.",
        ],
        "exercise": "Build a small page with a heading, a form, and a button that displays a confirmation message.",
        "resources": [
            {
                "title": "MDN Learn web development",
                "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development",
            },
        ],
    },
    {
        "slug": "automation-principles",
        "title": "Test automation principles",
        "category": "Automation",
        "level": "Beginner",
        "duration": "30 min",
        "summary": "Decide what to automate and keep automated checks reliable and maintainable.",
        "outcomes": [
            "Choose checks that benefit from repeatable automation.",
            "Keep test data and setup independent between tests.",
            "Prefer clear assertions and resilient selectors.",
        ],
        "exercise": "Pick a repetitive manual check and describe its setup, action, and observable result.",
        "resources": [
            {
                "title": "The Practical Test Pyramid",
                "url": "https://martinfowler.com/articles/practical-test-pyramid.html",
            },
        ],
    },
    {
        "slug": "robot-framework",
        "title": "Robot Framework",
        "category": "Automation",
        "level": "Beginner",
        "duration": "45 min",
        "summary": "Write readable keyword-driven tests and organize reusable setup and actions.",
        "outcomes": [
            "Understand test suites, test cases, keywords, and variables.",
            "Use libraries to interact with applications.",
            "Read reports to investigate failed steps.",
        ],
        "exercise": "Create a test case with a setup keyword, two actions, and one clear verification.",
        "resources": [
            {
                "title": "Robot Framework User Guide",
                "url": "https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html",
            },
        ],
    },
    {
        "slug": "selenium",
        "title": "Browser automation with Selenium",
        "category": "Automation",
        "level": "Intermediate",
        "duration": "45 min",
        "summary": "Control a browser, locate elements, perform actions, and verify web application behavior.",
        "outcomes": [
            "Use stable locators to identify page elements.",
            "Wait for expected page states instead of relying on timing alone.",
            "Structure browser checks for repeatable runs.",
        ],
        "exercise": "Automate a sign-in form and verify that a known page heading appears after success.",
        "resources": [
            {
                "title": "Selenium documentation",
                "url": "https://www.selenium.dev/documentation/",
            },
        ],
    },
    {
        "slug": "playwright",
        "title": "Browser automation with Playwright",
        "category": "Automation",
        "level": "Intermediate",
        "duration": "45 min",
        "summary": "Build browser tests with accessible locators, auto-waiting, and useful traces.",
        "outcomes": [
            "Find elements by role, label, and visible text.",
            "Use assertions that wait for the expected state.",
            "Run tests across browser engines.",
        ],
        "exercise": "Write a test that opens a page, submits a form, and checks its confirmation message.",
        "resources": [
            {
                "title": "Playwright for Python",
                "url": "https://playwright.dev/python/",
            },
        ],
    },
    {
        "slug": "api-testing",
        "title": "API testing",
        "category": "API Testing",
        "level": "Beginner",
        "duration": "40 min",
        "summary": "Check HTTP requests and responses, including status codes, data, and error cases.",
        "outcomes": [
            "Recognize common HTTP methods and status codes.",
            "Validate response structure and important fields.",
            "Test both expected and invalid request data.",
        ],
        "exercise": "Send a GET request to a public practice API and check its status and one response field.",
        "resources": [
            {
                "title": "Postman: Send your first API request",
                "url": "https://learning.postman.com/docs/getting-started/first-steps/sending-the-first-request/",
            },
        ],
    },
    {
        "slug": "git-and-github",
        "title": "Git and GitHub basics",
        "category": "Tools & Delivery",
        "level": "Beginner",
        "duration": "40 min",
        "summary": "Track changes, work with branches, and share code through reviewable changes.",
        "outcomes": [
            "Create commits that describe focused changes.",
            "Use branches to isolate work.",
            "Understand the purpose of pull requests and code review.",
        ],
        "exercise": "Make a branch, change a file, commit it, and review the resulting diff.",
        "resources": [
            {
                "title": "Pro Git book",
                "url": "https://git-scm.com/book/en/v2",
            },
            {
                "title": "GitHub Skills",
                "url": "https://skills.github.com/",
            },
        ],
    },
    {
        "slug": "ci-cd",
        "title": "CI/CD and automated checks",
        "category": "Tools & Delivery",
        "level": "Intermediate",
        "duration": "35 min",
        "summary": "Run builds and tests automatically so teams get feedback on every change.",
        "outcomes": [
            "Describe the purpose of continuous integration.",
            "Identify checks that belong in a pull request workflow.",
            "Read a failed workflow and locate the failing step.",
        ],
        "exercise": "Sketch a workflow that installs dependencies and runs a small test suite on each pull request.",
        "resources": [
            {
                "title": "GitHub Actions documentation",
                "url": "https://docs.github.com/en/actions",
            },
        ],
    },
    {
        "slug": "sql-and-data",
        "title": "SQL and database testing",
        "category": "Data",
        "level": "Beginner",
        "duration": "40 min",
        "summary": "Query stored data and verify that application changes persist correctly.",
        "outcomes": [
            "Read basic SELECT queries and filters.",
            "Check records created or updated by an application action.",
            "Consider data integrity and cleanup in test scenarios.",
        ],
        "exercise": "Write a query that finds records matching a chosen status and checks the result count.",
        "resources": [
            {
                "title": "SQLite documentation",
                "url": "https://www.sqlite.org/docs.html",
            },
        ],
    },
]

CATEGORIES = [
    "Testing Foundations",
    "Programming",
    "Web Development",
    "Automation",
    "API Testing",
    "Tools & Delivery",
    "Data",
]

TOPICS_BY_SLUG = {topic["slug"]: topic for topic in TOPICS}
