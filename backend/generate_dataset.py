import csv

# Dataset of interview questions

# Comprehensive interview questions dataset for 30+ job roles
dataset = [
    # Python Developer (10 questions)
    {"Job_Title": "Python Developer", "Question": "Explain the difference between Python lists and tuples", "Ideal_Answer_Keywords": "list, tuple, mutable, immutable, memory", "Difficulty": "Medium"},
    {"Job_Title": "Python Developer", "Question": "What are Python decorators and how do you use them?", "Ideal_Answer_Keywords": "decorator, function, wrapper, @, modify", "Difficulty": "Medium"},
    {"Job_Title": "Python Developer", "Question": "How do you handle exceptions in Python?", "Ideal_Answer_Keywords": "try, except, finally, raise, error", "Difficulty": "Easy"},
    {"Job_Title": "Python Developer", "Question": "Explain the concept of generators in Python", "Ideal_Answer_Keywords": "yield, iterator, memory, lazy, efficient", "Difficulty": "Hard"},
    {"Job_Title": "Python Developer", "Question": "What is the difference between __init__ and __new__ methods?", "Ideal_Answer_Keywords": "constructor, instance, object, initialization", "Difficulty": "Hard"},
    {"Job_Title": "Python Developer", "Question": "How does garbage collection work in Python?", "Ideal_Answer_Keywords": "reference, counting, memory, cleanup, cycle", "Difficulty": "Medium"},
    {"Job_Title": "Python Developer", "Question": "Explain multithreading vs multiprocessing in Python", "Ideal_Answer_Keywords": "thread, process, GIL, parallel, concurrent", "Difficulty": "Hard"},
    {"Job_Title": "Python Developer", "Question": "What are Python's *args and **kwargs?", "Ideal_Answer_Keywords": "arguments, variable, parameters, unpacking", "Difficulty": "Easy"},
    {"Job_Title": "Python Developer", "Question": "How do you optimize Python code for performance?", "Ideal_Answer_Keywords": "profiling, bottleneck, algorithm, data structure, caching", "Difficulty": "Medium"},
    {"Job_Title": "Python Developer", "Question": "Explain context managers and the with statement", "Ideal_Answer_Keywords": "context, resource, cleanup, __enter__, __exit__", "Difficulty": "Medium"},
    
    # Data Analyst (10 questions)
    {"Job_Title": "Data Analyst", "Question": "Explain the difference between INNER JOIN and LEFT JOIN in SQL", "Ideal_Answer_Keywords": "inner, left, join, rows, matching, null", "Difficulty": "Easy"},
    {"Job_Title": "Data Analyst", "Question": "What is normalization in databases and why is it important?", "Ideal_Answer_Keywords": "normalization, redundancy, tables, integrity, dependency", "Difficulty": "Medium"},
    {"Job_Title": "Data Analyst", "Question": "How would you handle missing data in a dataset?", "Ideal_Answer_Keywords": "missing, null, imputation, drop, mean, median", "Difficulty": "Easy"},
    {"Job_Title": "Data Analyst", "Question": "Explain the difference between correlation and causation", "Ideal_Answer_Keywords": "correlation, causation, relationship, statistical, confounding", "Difficulty": "Medium"},
    {"Job_Title": "Data Analyst", "Question": "What is the purpose of data visualization and which tools do you use?", "Ideal_Answer_Keywords": "visualization, charts, tableau, powerbi, matplotlib, insights", "Difficulty": "Easy"},
    {"Job_Title": "Data Analyst", "Question": "How do you identify and handle outliers in data?", "Ideal_Answer_Keywords": "outliers, IQR, standard deviation, detection, remove", "Difficulty": "Medium"},
    {"Job_Title": "Data Analyst", "Question": "Explain the ETL process", "Ideal_Answer_Keywords": "extract, transform, load, pipeline, data warehouse", "Difficulty": "Medium"},
    {"Job_Title": "Data Analyst", "Question": "What are window functions in SQL and when would you use them?", "Ideal_Answer_Keywords": "window, partition, rank, row_number, aggregate", "Difficulty": "Hard"},
    {"Job_Title": "Data Analyst", "Question": "How do you ensure data quality in your analysis?", "Ideal_Answer_Keywords": "validation, consistency, accuracy, completeness, integrity", "Difficulty": "Medium"},
    {"Job_Title": "Data Analyst", "Question": "Describe a time when you had to present complex data findings to non-technical stakeholders", "Ideal_Answer_Keywords": "communication, visualization, simplify, storytelling, insights", "Difficulty": "Easy"},
    
    # Data Scientist (10 questions)
    {"Job_Title": "Data Scientist", "Question": "Explain the bias-variance tradeoff", "Ideal_Answer_Keywords": "bias, variance, tradeoff, overfitting, underfitting, model", "Difficulty": "Hard"},
    {"Job_Title": "Data Scientist", "Question": "What is the difference between supervised and unsupervised learning?", "Ideal_Answer_Keywords": "supervised, unsupervised, labeled, clustering, classification", "Difficulty": "Easy"},
    {"Job_Title": "Data Scientist", "Question": "How do you evaluate a machine learning model?", "Ideal_Answer_Keywords": "accuracy, precision, recall, F1, confusion matrix, ROC", "Difficulty": "Medium"},
    {"Job_Title": "Data Scientist", "Question": "Explain cross-validation and why it is important", "Ideal_Answer_Keywords": "cross-validation, k-fold, overfitting, generalization, testing", "Difficulty": "Medium"},
    {"Job_Title": "Data Scientist", "Question": "What is regularization and when would you use it?", "Ideal_Answer_Keywords": "regularization, L1, L2, overfitting, penalty, ridge, lasso", "Difficulty": "Hard"},
    {"Job_Title": "Data Scientist", "Question": "Describe the Random Forest algorithm", "Ideal_Answer_Keywords": "random forest, trees, ensemble, bagging, feature importance", "Difficulty": "Medium"},
    {"Job_Title": "Data Scientist", "Question": "How do you handle imbalanced datasets?", "Ideal_Answer_Keywords": "imbalanced, SMOTE, undersampling, oversampling, class weight", "Difficulty": "Hard"},
    {"Job_Title": "Data Scientist", "Question": "Explain dimensionality reduction techniques", "Ideal_Answer_Keywords": "PCA, t-SNE, dimensionality, features, curse, compression", "Difficulty": "Hard"},
    {"Job_Title": "Data Scientist", "Question": "What is the difference between bagging and boosting?", "Ideal_Answer_Keywords": "bagging, boosting, ensemble, parallel, sequential, weak learners", "Difficulty": "Hard"},
    {"Job_Title": "Data Scientist", "Question": "How do you deploy a machine learning model to production?", "Ideal_Answer_Keywords": "deployment, API, docker, monitoring, pipeline, serving", "Difficulty": "Medium"},
    
    # Machine Learning Engineer (10 questions)
    {"Job_Title": "Machine Learning Engineer", "Question": "Explain the architecture of a neural network", "Ideal_Answer_Keywords": "neural, layers, activation, weights, forward, backward", "Difficulty": "Medium"},
    {"Job_Title": "Machine Learning Engineer", "Question": "What is gradient descent and how does it work?", "Ideal_Answer_Keywords": "gradient, descent, optimization, learning rate, convergence", "Difficulty": "Medium"},
    {"Job_Title": "Machine Learning Engineer", "Question": "How do you optimize hyperparameters?", "Ideal_Answer_Keywords": "hyperparameter, grid search, random search, bayesian, tuning", "Difficulty": "Medium"},
    {"Job_Title": "Machine Learning Engineer", "Question": "Explain transfer learning and its benefits", "Ideal_Answer_Keywords": "transfer, pretrained, fine-tuning, features, weights", "Difficulty": "Hard"},
    {"Job_Title": "Machine Learning Engineer", "Question": "What is the difference between batch and online learning?", "Ideal_Answer_Keywords": "batch, online, streaming, incremental, real-time", "Difficulty": "Medium"},
    {"Job_Title": "Machine Learning Engineer", "Question": "How do you handle feature engineering?", "Ideal_Answer_Keywords": "feature, engineering, selection, extraction, transformation", "Difficulty": "Medium"},
    {"Job_Title": "Machine Learning Engineer", "Question": "Explain the concept of attention mechanism in deep learning", "Ideal_Answer_Keywords": "attention, transformer, weights, context, sequence", "Difficulty": "Hard"},
    {"Job_Title": "Machine Learning Engineer", "Question": "What are the challenges in deploying ML models at scale?", "Ideal_Answer_Keywords": "scalability, latency, monitoring, versioning, infrastructure", "Difficulty": "Hard"},
    {"Job_Title": "Machine Learning Engineer", "Question": "How do you prevent overfitting in neural networks?", "Ideal_Answer_Keywords": "overfitting, dropout, regularization, early stopping, validation", "Difficulty": "Medium"},
    {"Job_Title": "Machine Learning Engineer", "Question": "Explain the difference between CNNs and RNNs", "Ideal_Answer_Keywords": "CNN, RNN, convolutional, recurrent, image, sequence", "Difficulty": "Hard"},
    
    # Web Developer (10 questions)
    {"Job_Title": "Web Developer", "Question": "Explain the difference between HTML, CSS, and JavaScript", "Ideal_Answer_Keywords": "HTML, CSS, JavaScript, structure, styling, behavior", "Difficulty": "Easy"},
    {"Job_Title": "Web Developer", "Question": "What is responsive web design?", "Ideal_Answer_Keywords": "responsive, mobile, breakpoints, media queries, flexible", "Difficulty": "Easy"},
    {"Job_Title": "Web Developer", "Question": "Explain the concept of REST APIs", "Ideal_Answer_Keywords": "REST, API, HTTP, GET, POST, PUT, DELETE, stateless", "Difficulty": "Medium"},
    {"Job_Title": "Web Developer", "Question": "What is the difference between == and === in JavaScript?", "Ideal_Answer_Keywords": "equality, strict, type, coercion, comparison", "Difficulty": "Easy"},
    {"Job_Title": "Web Developer", "Question": "How do you optimize website performance?", "Ideal_Answer_Keywords": "performance, caching, minification, compression, lazy loading", "Difficulty": "Medium"},
    {"Job_Title": "Web Developer", "Question": "Explain the concept of promises in JavaScript", "Ideal_Answer_Keywords": "promise, async, await, callback, asynchronous", "Difficulty": "Medium"},
    {"Job_Title": "Web Developer", "Question": "What is CORS and why is it important?", "Ideal_Answer_Keywords": "CORS, cross-origin, security, browser, headers", "Difficulty": "Medium"},
    {"Job_Title": "Web Developer", "Question": "Describe the MVC architecture pattern", "Ideal_Answer_Keywords": "MVC, model, view, controller, separation, architecture", "Difficulty": "Medium"},
    {"Job_Title": "Web Developer", "Question": "How do you ensure web accessibility?", "Ideal_Answer_Keywords": "accessibility, ARIA, semantic, screen reader, WCAG", "Difficulty": "Medium"},
    {"Job_Title": "Web Developer", "Question": "What are web components and how do you use them?", "Ideal_Answer_Keywords": "web components, custom elements, shadow DOM, reusable", "Difficulty": "Hard"},
    
    # Java Developer (10 questions)
    {"Job_Title": "Java Developer", "Question": "Explain the concept of Object-Oriented Programming", "Ideal_Answer_Keywords": "OOP, encapsulation, inheritance, polymorphism, abstraction", "Difficulty": "Easy"},
    {"Job_Title": "Java Developer", "Question": "What is the difference between abstract class and interface?", "Ideal_Answer_Keywords": "abstract, interface, implementation, multiple inheritance", "Difficulty": "Medium"},
    {"Job_Title": "Java Developer", "Question": "Explain the Java memory model", "Ideal_Answer_Keywords": "heap, stack, garbage collection, memory, JVM", "Difficulty": "Hard"},
    {"Job_Title": "Java Developer", "Question": "What are Java streams and how do you use them?", "Ideal_Answer_Keywords": "streams, lambda, functional, filter, map, collect", "Difficulty": "Medium"},
    {"Job_Title": "Java Developer", "Question": "Explain exception handling in Java", "Ideal_Answer_Keywords": "exception, try, catch, finally, throw, checked, unchecked", "Difficulty": "Easy"},
    {"Job_Title": "Java Developer", "Question": "What is the difference between ArrayList and LinkedList?", "Ideal_Answer_Keywords": "ArrayList, LinkedList, performance, insertion, retrieval", "Difficulty": "Medium"},
    {"Job_Title": "Java Developer", "Question": "Explain multithreading in Java", "Ideal_Answer_Keywords": "thread, concurrent, synchronized, executor, parallel", "Difficulty": "Hard"},
    {"Job_Title": "Java Developer", "Question": "What is the Spring Framework and why is it used?", "Ideal_Answer_Keywords": "Spring, dependency injection, IoC, framework, enterprise", "Difficulty": "Medium"},
    {"Job_Title": "Java Developer", "Question": "Explain the SOLID principles", "Ideal_Answer_Keywords": "SOLID, single responsibility, open-closed, Liskov, interface, dependency", "Difficulty": "Hard"},
    {"Job_Title": "Java Developer", "Question": "What is JUnit and how do you write unit tests?", "Ideal_Answer_Keywords": "JUnit, testing, assertions, mock, test-driven", "Difficulty": "Medium"},
    
    # DevOps Engineer (10 questions)
    {"Job_Title": "DevOps Engineer", "Question": "Explain the CI/CD pipeline", "Ideal_Answer_Keywords": "CI, CD, continuous, integration, deployment, automation", "Difficulty": "Medium"},
    {"Job_Title": "DevOps Engineer", "Question": "What is Docker and how does it work?", "Ideal_Answer_Keywords": "Docker, container, image, isolation, lightweight", "Difficulty": "Medium"},
    {"Job_Title": "DevOps Engineer", "Question": "Explain the difference between Docker and Kubernetes", "Ideal_Answer_Keywords": "Docker, Kubernetes, orchestration, container, scaling", "Difficulty": "Medium"},
    {"Job_Title": "DevOps Engineer", "Question": "What is Infrastructure as Code?", "Ideal_Answer_Keywords": "IaC, Terraform, Ansible, automation, configuration", "Difficulty": "Medium"},
    {"Job_Title": "DevOps Engineer", "Question": "How do you monitor applications in production?", "Ideal_Answer_Keywords": "monitoring, Prometheus, Grafana, logs, metrics, alerts", "Difficulty": "Medium"},
    {"Job_Title": "DevOps Engineer", "Question": "Explain the concept of microservices", "Ideal_Answer_Keywords": "microservices, architecture, distributed, independent, scalable", "Difficulty": "Hard"},
    {"Job_Title": "DevOps Engineer", "Question": "What is blue-green deployment?", "Ideal_Answer_Keywords": "blue-green, deployment, zero-downtime, rollback, production", "Difficulty": "Medium"},
    {"Job_Title": "DevOps Engineer", "Question": "How do you ensure security in DevOps?", "Ideal_Answer_Keywords": "DevSecOps, security, scanning, vulnerability, compliance", "Difficulty": "Hard"},
    {"Job_Title": "DevOps Engineer", "Question": "Explain the concept of service mesh", "Ideal_Answer_Keywords": "service mesh, Istio, microservices, communication, observability", "Difficulty": "Hard"},
    {"Job_Title": "DevOps Engineer", "Question": "What is GitOps and how does it work?", "Ideal_Answer_Keywords": "GitOps, Git, declarative, automation, infrastructure", "Difficulty": "Medium"},
    
    # Marketing Executive (10 questions)
    {"Job_Title": "Marketing Executive", "Question": "What strategies would you use to increase brand awareness?", "Ideal_Answer_Keywords": "brand, awareness, social media, campaigns, SEO, content", "Difficulty": "Easy"},
    {"Job_Title": "Marketing Executive", "Question": "Explain the concept of SEO", "Ideal_Answer_Keywords": "SEO, search engine, keywords, ranking, optimization", "Difficulty": "Easy"},
    {"Job_Title": "Marketing Executive", "Question": "How do you handle a failed marketing campaign?", "Ideal_Answer_Keywords": "learn, analyze, feedback, pivot, metrics, improvement", "Difficulty": "Medium"},
    {"Job_Title": "Marketing Executive", "Question": "What is the difference between B2B and B2C marketing?", "Ideal_Answer_Keywords": "B2B, B2C, business, consumer, strategy, decision", "Difficulty": "Easy"},
    {"Job_Title": "Marketing Executive", "Question": "How do you measure marketing ROI?", "Ideal_Answer_Keywords": "ROI, metrics, conversion, revenue, cost, analytics", "Difficulty": "Medium"},
    {"Job_Title": "Marketing Executive", "Question": "Explain the marketing funnel", "Ideal_Answer_Keywords": "funnel, awareness, consideration, conversion, retention", "Difficulty": "Medium"},
    {"Job_Title": "Marketing Executive", "Question": "What is content marketing and why is it important?", "Ideal_Answer_Keywords": "content, marketing, value, engagement, audience, storytelling", "Difficulty": "Easy"},
    {"Job_Title": "Marketing Executive", "Question": "How do you segment your target audience?", "Ideal_Answer_Keywords": "segmentation, demographics, psychographics, behavior, targeting", "Difficulty": "Medium"},
    {"Job_Title": "Marketing Executive", "Question": "Describe your experience with email marketing campaigns", "Ideal_Answer_Keywords": "email, campaign, open rate, click-through, personalization", "Difficulty": "Easy"},
    {"Job_Title": "Marketing Executive", "Question": "How do you stay updated with marketing trends?", "Ideal_Answer_Keywords": "trends, learning, research, industry, networking, tools", "Difficulty": "Easy"},
    
    # Sales Executive (10 questions)
    {"Job_Title": "Sales Executive", "Question": "How do you qualify a lead?", "Ideal_Answer_Keywords": "lead, qualification, BANT, budget, authority, need, timeline", "Difficulty": "Medium"},
    {"Job_Title": "Sales Executive", "Question": "Describe your sales process from prospecting to closing", "Ideal_Answer_Keywords": "prospecting, pitch, objections, negotiation, closing, follow-up", "Difficulty": "Medium"},
    {"Job_Title": "Sales Executive", "Question": "How do you handle customer objections?", "Ideal_Answer_Keywords": "objections, listen, empathy, solutions, value, concerns", "Difficulty": "Medium"},
    {"Job_Title": "Sales Executive", "Question": "What CRM tools have you used?", "Ideal_Answer_Keywords": "CRM, Salesforce, HubSpot, tracking, pipeline, customer", "Difficulty": "Easy"},
    {"Job_Title": "Sales Executive", "Question": "How do you maintain relationships with existing clients?", "Ideal_Answer_Keywords": "relationship, retention, communication, value, upsell, cross-sell", "Difficulty": "Easy"},
    {"Job_Title": "Sales Executive", "Question": "Describe a time when you exceeded your sales targets", "Ideal_Answer_Keywords": "targets, achievement, strategy, persistence, results, metrics", "Difficulty": "Medium"},
    {"Job_Title": "Sales Executive", "Question": "How do you prioritize your sales activities?", "Ideal_Answer_Keywords": "prioritization, time management, high-value, pipeline, productivity", "Difficulty": "Medium"},
    {"Job_Title": "Sales Executive", "Question": "What is consultative selling?", "Ideal_Answer_Keywords": "consultative, needs, solutions, advisor, relationship, trust", "Difficulty": "Medium"},
    {"Job_Title": "Sales Executive", "Question": "How do you recover from a lost deal?", "Ideal_Answer_Keywords": "resilience, learn, feedback, improvement, move forward", "Difficulty": "Easy"},
    {"Job_Title": "Sales Executive", "Question": "Explain the importance of active listening in sales", "Ideal_Answer_Keywords": "listening, understanding, needs, questions, rapport, empathy", "Difficulty": "Easy"},
    
    # HR Executive (10 questions)
    {"Job_Title": "HR Executive", "Question": "How do you handle employee conflicts?", "Ideal_Answer_Keywords": "conflict, mediation, communication, resolution, fair, neutral", "Difficulty": "Medium"},
    {"Job_Title": "HR Executive", "Question": "Explain the recruitment process you follow", "Ideal_Answer_Keywords": "recruitment, sourcing, screening, interview, selection, onboarding", "Difficulty": "Easy"},
    {"Job_Title": "HR Executive", "Question": "What is employee engagement and why is it important?", "Ideal_Answer_Keywords": "engagement, motivation, retention, productivity, culture, satisfaction", "Difficulty": "Medium"},
    {"Job_Title": "HR Executive", "Question": "How do you ensure diversity and inclusion in the workplace?", "Ideal_Answer_Keywords": "diversity, inclusion, equity, policies, culture, awareness", "Difficulty": "Medium"},
    {"Job_Title": "HR Executive", "Question": "Describe your experience with performance management", "Ideal_Answer_Keywords": "performance, appraisal, feedback, goals, development, review", "Difficulty": "Medium"},
    {"Job_Title": "HR Executive", "Question": "How do you handle employee terminations?", "Ideal_Answer_Keywords": "termination, documentation, legal, dignity, communication, exit", "Difficulty": "Hard"},
    {"Job_Title": "HR Executive", "Question": "What is your approach to employee training and development?", "Ideal_Answer_Keywords": "training, development, skills, learning, growth, programs", "Difficulty": "Medium"},
    {"Job_Title": "HR Executive", "Question": "How do you maintain confidentiality in HR?", "Ideal_Answer_Keywords": "confidentiality, trust, privacy, sensitive, ethics, policies", "Difficulty": "Easy"},
    {"Job_Title": "HR Executive", "Question": "Explain the importance of employer branding", "Ideal_Answer_Keywords": "employer brand, reputation, talent, attraction, culture, value", "Difficulty": "Medium"},
    {"Job_Title": "HR Executive", "Question": "How do you manage employee benefits and compensation?", "Ideal_Answer_Keywords": "benefits, compensation, competitive, fair, packages, satisfaction", "Difficulty": "Medium"},
    
    # UI/UX Designer (10 questions)
    {"Job_Title": "UI/UX Designer", "Question": "Explain the difference between UI and UX design", "Ideal_Answer_Keywords": "UI, UX, interface, experience, visual, usability", "Difficulty": "Easy"},
    {"Job_Title": "UI/UX Designer", "Question": "What is your design process?", "Ideal_Answer_Keywords": "research, wireframe, prototype, testing, iteration, feedback", "Difficulty": "Medium"},
    {"Job_Title": "UI/UX Designer", "Question": "How do you conduct user research?", "Ideal_Answer_Keywords": "research, interview, survey, persona, observation, data", "Difficulty": "Medium"},
    {"Job_Title": "UI/UX Designer", "Question": "What design tools do you use?", "Ideal_Answer_Keywords": "Figma, Sketch, Adobe XD, prototyping, collaboration", "Difficulty": "Easy"},
    {"Job_Title": "UI/UX Designer", "Question": "Explain the concept of information architecture", "Ideal_Answer_Keywords": "information architecture, structure, navigation, hierarchy, organization", "Difficulty": "Medium"},
    {"Job_Title": "UI/UX Designer", "Question": "How do you ensure your designs are accessible?", "Ideal_Answer_Keywords": "accessibility, WCAG, inclusive, contrast, keyboard, screen reader", "Difficulty": "Medium"},
    {"Job_Title": "UI/UX Designer", "Question": "What is A/B testing and how do you use it?", "Ideal_Answer_Keywords": "A/B testing, experiment, variants, data, optimization, conversion", "Difficulty": "Medium"},
    {"Job_Title": "UI/UX Designer", "Question": "Describe a challenging design problem you solved", "Ideal_Answer_Keywords": "problem, solution, user needs, constraints, iteration, impact", "Difficulty": "Hard"},
    {"Job_Title": "UI/UX Designer", "Question": "How do you handle design feedback?", "Ideal_Answer_Keywords": "feedback, open-minded, rationale, collaboration, improvement", "Difficulty": "Easy"},
    {"Job_Title": "UI/UX Designer", "Question": "Explain the importance of design systems", "Ideal_Answer_Keywords": "design system, consistency, components, scalability, efficiency", "Difficulty": "Medium"},
    
    # Project Manager (10 questions)
    {"Job_Title": "Project Manager", "Question": "What project management methodologies do you use?", "Ideal_Answer_Keywords": "Agile, Scrum, Waterfall, Kanban, methodology, framework", "Difficulty": "Easy"},
    {"Job_Title": "Project Manager", "Question": "How do you handle scope creep?", "Ideal_Answer_Keywords": "scope creep, change management, documentation, stakeholder, baseline", "Difficulty": "Medium"},
    {"Job_Title": "Project Manager", "Question": "Explain the critical path method", "Ideal_Answer_Keywords": "critical path, dependencies, timeline, project schedule, duration", "Difficulty": "Hard"},
    {"Job_Title": "Project Manager", "Question": "How do you manage project risks?", "Ideal_Answer_Keywords": "risk, identification, assessment, mitigation, contingency, monitoring", "Difficulty": "Medium"},
    {"Job_Title": "Project Manager", "Question": "What tools do you use for project management?", "Ideal_Answer_Keywords": "Jira, Trello, Asana, MS Project, tools, tracking", "Difficulty": "Easy"},
    {"Job_Title": "Project Manager", "Question": "How do you communicate with stakeholders?", "Ideal_Answer_Keywords": "communication, stakeholder, updates, transparency, meetings, reports", "Difficulty": "Medium"},
    {"Job_Title": "Project Manager", "Question": "Describe a time when a project failed and what you learned", "Ideal_Answer_Keywords": "failure, lessons, reflection, improvement, accountability", "Difficulty": "Hard"},
    {"Job_Title": "Project Manager", "Question": "How do you motivate your team?", "Ideal_Answer_Keywords": "motivation, leadership, recognition, empowerment, support, goals", "Difficulty": "Medium"},
    {"Job_Title": "Project Manager", "Question": "What is the project management triangle?", "Ideal_Answer_Keywords": "triangle, scope, time, cost, quality, constraints, balance", "Difficulty": "Medium"},
    {"Job_Title": "Project Manager", "Question": "How do you manage remote or distributed teams?", "Ideal_Answer_Keywords": "remote, communication, tools, timezone, collaboration, trust", "Difficulty": "Medium"},
    
    # Business Analyst (10 questions)
    {"Job_Title": "Business Analyst", "Question": "What is requirements gathering and how do you do it?", "Ideal_Answer_Keywords": "requirements, stakeholder, elicitation, documentation, analysis", "Difficulty": "Medium"},
    {"Job_Title": "Business Analyst", "Question": "Explain the difference between functional and non-functional requirements", "Ideal_Answer_Keywords": "functional, non-functional, performance, usability, requirements", "Difficulty": "Medium"},
    {"Job_Title": "Business Analyst", "Question": "What is SWOT analysis?", "Ideal_Answer_Keywords": "SWOT, strengths, weaknesses, opportunities, threats, strategic", "Difficulty": "Easy"},
    {"Job_Title": "Business Analyst", "Question": "How do you create use cases?", "Ideal_Answer_Keywords": "use case, actor, scenario, flow, documentation, interaction", "Difficulty": "Medium"},
    {"Job_Title": "Business Analyst", "Question": "What tools do you use for business analysis?", "Ideal_Answer_Keywords": "tools, Visio, Excel, JIRA, documentation, modeling", "Difficulty": "Easy"},
    {"Job_Title": "Business Analyst", "Question": "How do you handle conflicting stakeholder requirements?", "Ideal_Answer_Keywords": "conflict, prioritization, negotiation, compromise, consensus", "Difficulty": "Hard"},
    {"Job_Title": "Business Analyst", "Question": "Explain the concept of process mapping", "Ideal_Answer_Keywords": "process, mapping, flowchart, workflow, improvement, optimization", "Difficulty": "Medium"},
    {"Job_Title": "Business Analyst", "Question": "What is gap analysis?", "Ideal_Answer_Keywords": "gap, current state, future state, analysis, improvement", "Difficulty": "Medium"},
    {"Job_Title": "Business Analyst", "Question": "How do you validate requirements?", "Ideal_Answer_Keywords": "validation, review, stakeholder, testing, acceptance, criteria", "Difficulty": "Medium"},
    {"Job_Title": "Business Analyst", "Question": "Describe your experience with Agile BA practices", "Ideal_Answer_Keywords": "Agile, user stories, backlog, sprint, iterative, collaboration", "Difficulty": "Medium"},
    
    # QA Engineer (10 questions)
    {"Job_Title": "QA Engineer", "Question": "What is the difference between manual and automation testing?", "Ideal_Answer_Keywords": "manual, automation, testing, efficiency, repetitive, exploratory", "Difficulty": "Easy"},
    {"Job_Title": "QA Engineer", "Question": "Explain the software testing life cycle", "Ideal_Answer_Keywords": "STLC, planning, design, execution, reporting, closure", "Difficulty": "Medium"},
    {"Job_Title": "QA Engineer", "Question": "What automation tools have you used?", "Ideal_Answer_Keywords": "Selenium, Cypress, Playwright, JUnit, TestNG, automation", "Difficulty": "Easy"},
    {"Job_Title": "QA Engineer", "Question": "How do you write test cases?", "Ideal_Answer_Keywords": "test case, scenario, steps, expected, actual, coverage", "Difficulty": "Easy"},
    {"Job_Title": "QA Engineer", "Question": "What is regression testing?", "Ideal_Answer_Keywords": "regression, testing, changes, existing, functionality, bugs", "Difficulty": "Easy"},
    {"Job_Title": "QA Engineer", "Question": "Explain the difference between smoke and sanity testing", "Ideal_Answer_Keywords": "smoke, sanity, testing, build, critical, functionality", "Difficulty": "Medium"},
    {"Job_Title": "QA Engineer", "Question": "How do you prioritize testing activities?", "Ideal_Answer_Keywords": "prioritization, risk, critical, impact, resources, time", "Difficulty": "Medium"},
    {"Job_Title": "QA Engineer", "Question": "What is API testing and how do you perform it?", "Ideal_Answer_Keywords": "API, testing, Postman, REST, endpoints, validation", "Difficulty": "Medium"},
    {"Job_Title": "QA Engineer", "Question": "How do you report and track bugs?", "Ideal_Answer_Keywords": "bug, report, JIRA, severity, priority, reproduction, tracking", "Difficulty": "Easy"},
    {"Job_Title": "QA Engineer", "Question": "Explain performance testing and its types", "Ideal_Answer_Keywords": "performance, load, stress, scalability, response time, testing", "Difficulty": "Hard"},
    
    # Digital Marketing Specialist (10 questions)
    {"Job_Title": "Digital Marketing Specialist", "Question": "What is PPC advertising and how does it work?", "Ideal_Answer_Keywords": "PPC, pay-per-click, ads, Google Ads, bidding, keywords", "Difficulty": "Easy"},
    {"Job_Title": "Digital Marketing Specialist", "Question": "How do you measure the success of a digital campaign?", "Ideal_Answer_Keywords": "KPI, metrics, ROI, conversion, engagement, analytics", "Difficulty": "Medium"},
    {"Job_Title": "Digital Marketing Specialist", "Question": "Explain Google Analytics and how you use it", "Ideal_Answer_Keywords": "Google Analytics, traffic, behavior, conversion, tracking, insights", "Difficulty": "Medium"},
    {"Job_Title": "Digital Marketing Specialist", "Question": "What is remarketing and how does it work?", "Ideal_Answer_Keywords": "remarketing, retargeting, cookies, pixel, ads, conversion", "Difficulty": "Medium"},
    {"Job_Title": "Digital Marketing Specialist", "Question": "How do you optimize landing pages for conversions?", "Ideal_Answer_Keywords": "landing page, CRO, A/B testing, CTA, optimization, conversion", "Difficulty": "Medium"},
    {"Job_Title": "Digital Marketing Specialist", "Question": "What is marketing automation?", "Ideal_Answer_Keywords": "automation, workflow, email, nurturing, CRM, personalization", "Difficulty": "Medium"},
    {"Job_Title": "Digital Marketing Specialist", "Question": "Explain social media advertising strategies", "Ideal_Answer_Keywords": "social media, Facebook, Instagram, targeting, engagement, ads", "Difficulty": "Easy"},
    {"Job_Title": "Digital Marketing Specialist", "Question": "How do you conduct keyword research for SEO?", "Ideal_Answer_Keywords": "keyword, research, SEO, search volume, competition, intent", "Difficulty": "Medium"},
    {"Job_Title": "Digital Marketing Specialist", "Question": "What is influencer marketing?", "Ideal_Answer_Keywords": "influencer, collaboration, reach, authenticity, social proof", "Difficulty": "Easy"},
    {"Job_Title": "Digital Marketing Specialist", "Question": "How do you stay updated with digital marketing trends?", "Ideal_Answer_Keywords": "trends, learning, blogs, webinars, testing, industry", "Difficulty": "Easy"},
    
    # Content Writer (10 questions)
    {"Job_Title": "Content Writer", "Question": "What is your content creation process?", "Ideal_Answer_Keywords": "research, outline, draft, editing, proofreading, publishing", "Difficulty": "Easy"},
    {"Job_Title": "Content Writer", "Question": "How do you write SEO-friendly content?", "Ideal_Answer_Keywords": "SEO, keywords, meta, readability, structure, optimization", "Difficulty": "Medium"},
    {"Job_Title": "Content Writer", "Question": "Explain the importance of storytelling in content", "Ideal_Answer_Keywords": "storytelling, narrative, engagement, emotion, connection, audience", "Difficulty": "Medium"},
    {"Job_Title": "Content Writer", "Question": "How do you adapt your writing style for different audiences?", "Ideal_Answer_Keywords": "audience, tone, voice, adaptation, demographics, purpose", "Difficulty": "Medium"},
    {"Job_Title": "Content Writer", "Question": "What tools do you use for content writing?", "Ideal_Answer_Keywords": "Grammarly, Hemingway, WordPress, Google Docs, tools", "Difficulty": "Easy"},
    {"Job_Title": "Content Writer", "Question": "How do you handle writer's block?", "Ideal_Answer_Keywords": "creativity, break, research, inspiration, brainstorming", "Difficulty": "Easy"},
    {"Job_Title": "Content Writer", "Question": "What is content strategy?", "Ideal_Answer_Keywords": "strategy, planning, goals, audience, calendar, distribution", "Difficulty": "Medium"},
    {"Job_Title": "Content Writer", "Question": "How do you measure content performance?", "Ideal_Answer_Keywords": "analytics, engagement, traffic, conversion, metrics, ROI", "Difficulty": "Medium"},
    {"Job_Title": "Content Writer", "Question": "Describe your experience with different content formats", "Ideal_Answer_Keywords": "blog, article, social, email, video script, whitepaper", "Difficulty": "Easy"},
    {"Job_Title": "Content Writer", "Question": "How do you ensure content originality and avoid plagiarism?", "Ideal_Answer_Keywords": "originality, plagiarism, research, citation, tools, ethics", "Difficulty": "Easy"},
    
    # Graphic Designer (10 questions)
    {"Job_Title": "Graphic Designer", "Question": "What design software do you use?", "Ideal_Answer_Keywords": "Adobe, Photoshop, Illustrator, InDesign, Figma, software", "Difficulty": "Easy"},
    {"Job_Title": "Graphic Designer", "Question": "Explain the principles of design", "Ideal_Answer_Keywords": "balance, contrast, hierarchy, alignment, proximity, repetition", "Difficulty": "Medium"},
    {"Job_Title": "Graphic Designer", "Question": "What is your design process from concept to final delivery?", "Ideal_Answer_Keywords": "brief, research, sketches, iterations, feedback, delivery", "Difficulty": "Medium"},
    {"Job_Title": "Graphic Designer", "Question": "How do you choose color palettes for a project?", "Ideal_Answer_Keywords": "color, psychology, brand, contrast, harmony, mood", "Difficulty": "Medium"},
    {"Job_Title": "Graphic Designer", "Question": "What is typography and why is it important?", "Ideal_Answer_Keywords": "typography, fonts, readability, hierarchy, design, communication", "Difficulty": "Easy"},
    {"Job_Title": "Graphic Designer", "Question": "How do you handle design revisions and client feedback?", "Ideal_Answer_Keywords": "feedback, revisions, communication, flexibility, professional", "Difficulty": "Easy"},
    {"Job_Title": "Graphic Designer", "Question": "Explain the difference between raster and vector graphics", "Ideal_Answer_Keywords": "raster, vector, pixels, scalability, resolution, formats", "Difficulty": "Medium"},
    {"Job_Title": "Graphic Designer", "Question": "How do you stay inspired and updated with design trends?", "Ideal_Answer_Keywords": "inspiration, trends, Behance, Dribbble, learning, experimentation", "Difficulty": "Easy"},
    {"Job_Title": "Graphic Designer", "Question": "What is brand identity and how do you create it?", "Ideal_Answer_Keywords": "brand, identity, logo, guidelines, consistency, visual", "Difficulty": "Medium"},
    {"Job_Title": "Graphic Designer", "Question": "Describe a challenging design project you completed", "Ideal_Answer_Keywords": "challenge, solution, creativity, constraints, outcome, learning", "Difficulty": "Medium"},
    
    # Cloud Engineer (10 questions)
    {"Job_Title": "Cloud Engineer", "Question": "What cloud platforms have you worked with?", "Ideal_Answer_Keywords": "AWS, Azure, GCP, cloud, platform, experience", "Difficulty": "Easy"},
    {"Job_Title": "Cloud Engineer", "Question": "Explain the difference between IaaS, PaaS, and SaaS", "Ideal_Answer_Keywords": "IaaS, PaaS, SaaS, infrastructure, platform, software, service", "Difficulty": "Medium"},
    {"Job_Title": "Cloud Engineer", "Question": "How do you ensure cloud security?", "Ideal_Answer_Keywords": "security, IAM, encryption, compliance, monitoring, best practices", "Difficulty": "Hard"},
    {"Job_Title": "Cloud Engineer", "Question": "What is auto-scaling and how does it work?", "Ideal_Answer_Keywords": "auto-scaling, elasticity, load, resources, automatic, efficiency", "Difficulty": "Medium"},
    {"Job_Title": "Cloud Engineer", "Question": "Explain serverless computing", "Ideal_Answer_Keywords": "serverless, Lambda, functions, event-driven, managed, scalable", "Difficulty": "Medium"},
    {"Job_Title": "Cloud Engineer", "Question": "How do you optimize cloud costs?", "Ideal_Answer_Keywords": "cost, optimization, reserved, spot, monitoring, rightsizing", "Difficulty": "Medium"},
    {"Job_Title": "Cloud Engineer", "Question": "What is a VPC and why is it important?", "Ideal_Answer_Keywords": "VPC, virtual, network, isolation, subnets, security", "Difficulty": "Medium"},
    {"Job_Title": "Cloud Engineer", "Question": "Explain cloud storage options", "Ideal_Answer_Keywords": "storage, S3, block, object, file, database, archive", "Difficulty": "Medium"},
    {"Job_Title": "Cloud Engineer", "Question": "How do you implement disaster recovery in the cloud?", "Ideal_Answer_Keywords": "disaster recovery, backup, replication, RTO, RPO, failover", "Difficulty": "Hard"},
    {"Job_Title": "Cloud Engineer", "Question": "What is cloud migration and what are the challenges?", "Ideal_Answer_Keywords": "migration, strategy, lift-and-shift, refactor, challenges, planning", "Difficulty": "Hard"},
    
    # Database Administrator (10 questions)
    {"Job_Title": "Database Administrator", "Question": "What database systems have you worked with?", "Ideal_Answer_Keywords": "MySQL, PostgreSQL, Oracle, SQL Server, MongoDB, database", "Difficulty": "Easy"},
    {"Job_Title": "Database Administrator", "Question": "How do you optimize database performance?", "Ideal_Answer_Keywords": "optimization, indexing, query, tuning, performance, monitoring", "Difficulty": "Hard"},
    {"Job_Title": "Database Administrator", "Question": "Explain database backup and recovery strategies", "Ideal_Answer_Keywords": "backup, recovery, full, incremental, differential, restoration", "Difficulty": "Medium"},
    {"Job_Title": "Database Administrator", "Question": "What is database replication?", "Ideal_Answer_Keywords": "replication, master, slave, synchronization, availability, copies", "Difficulty": "Medium"},
    {"Job_Title": "Database Administrator", "Question": "How do you ensure database security?", "Ideal_Answer_Keywords": "security, permissions, encryption, auditing, access control, compliance", "Difficulty": "Medium"},
    {"Job_Title": "Database Administrator", "Question": "Explain ACID properties in databases", "Ideal_Answer_Keywords": "ACID, atomicity, consistency, isolation, durability, transactions", "Difficulty": "Hard"},
    {"Job_Title": "Database Administrator", "Question": "What is database sharding?", "Ideal_Answer_Keywords": "sharding, partitioning, horizontal, scalability, distributed", "Difficulty": "Hard"},
    {"Job_Title": "Database Administrator", "Question": "How do you monitor database health?", "Ideal_Answer_Keywords": "monitoring, performance, metrics, logs, alerts, tools", "Difficulty": "Medium"},
    {"Job_Title": "Database Administrator", "Question": "What is the difference between clustered and non-clustered indexes?", "Ideal_Answer_Keywords": "clustered, non-clustered, index, performance, physical, logical", "Difficulty": "Medium"},
    {"Job_Title": "Database Administrator", "Question": "How do you handle database migrations?", "Ideal_Answer_Keywords": "migration, planning, testing, downtime, rollback, validation", "Difficulty": "Hard"},
    
    # Network Engineer (10 questions)
    {"Job_Title": "Network Engineer", "Question": "Explain the OSI model", "Ideal_Answer_Keywords": "OSI, layers, physical, data link, network, transport, application", "Difficulty": "Medium"},
    {"Job_Title": "Network Engineer", "Question": "What is the difference between TCP and UDP?", "Ideal_Answer_Keywords": "TCP, UDP, protocol, reliable, connectionless, transport", "Difficulty": "Medium"},
    {"Job_Title": "Network Engineer", "Question": "How do you troubleshoot network connectivity issues?", "Ideal_Answer_Keywords": "troubleshooting, ping, traceroute, logs, tools, methodology", "Difficulty": "Medium"},
    {"Job_Title": "Network Engineer", "Question": "What is subnetting and why is it used?", "Ideal_Answer_Keywords": "subnetting, IP, network, segmentation, CIDR, efficiency", "Difficulty": "Hard"},
    {"Job_Title": "Network Engineer", "Question": "Explain VPN and its types", "Ideal_Answer_Keywords": "VPN, virtual, private, tunneling, site-to-site, remote access", "Difficulty": "Medium"},
    {"Job_Title": "Network Engineer", "Question": "What is DNS and how does it work?", "Ideal_Answer_Keywords": "DNS, domain, name, resolution, IP, records", "Difficulty": "Easy"},
    {"Job_Title": "Network Engineer", "Question": "How do you secure a network?", "Ideal_Answer_Keywords": "security, firewall, IDS, IPS, encryption, policies, access", "Difficulty": "Hard"},
    {"Job_Title": "Network Engineer", "Question": "What is VLAN and why is it important?", "Ideal_Answer_Keywords": "VLAN, virtual, LAN, segmentation, broadcast, isolation", "Difficulty": "Medium"},
    {"Job_Title": "Network Engineer", "Question": "Explain routing protocols", "Ideal_Answer_Keywords": "routing, protocol, OSPF, BGP, RIP, dynamic, static", "Difficulty": "Hard"},
    {"Job_Title": "Network Engineer", "Question": "What tools do you use for network monitoring?", "Ideal_Answer_Keywords": "monitoring, Wireshark, Nagios, PRTG, tools, analysis", "Difficulty": "Easy"},
    
    # Financial Analyst (10 questions)
    {"Job_Title": "Financial Analyst", "Question": "What financial modeling techniques do you use?", "Ideal_Answer_Keywords": "modeling, DCF, valuation, forecasting, Excel, financial", "Difficulty": "Hard"},
    {"Job_Title": "Financial Analyst", "Question": "Explain financial statements and their importance", "Ideal_Answer_Keywords": "financial statements, balance sheet, income, cash flow, analysis", "Difficulty": "Medium"},
    {"Job_Title": "Financial Analyst", "Question": "How do you perform variance analysis?", "Ideal_Answer_Keywords": "variance, analysis, budget, actual, deviation, investigation", "Difficulty": "Medium"},
    {"Job_Title": "Financial Analyst", "Question": "What is NPV and how do you calculate it?", "Ideal_Answer_Keywords": "NPV, net present value, cash flows, discount, investment", "Difficulty": "Hard"},
    {"Job_Title": "Financial Analyst", "Question": "How do you assess investment opportunities?", "Ideal_Answer_Keywords": "investment, ROI, risk, return, analysis, due diligence", "Difficulty": "Medium"},
    {"Job_Title": "Financial Analyst", "Question": "Explain ratio analysis", "Ideal_Answer_Keywords": "ratio, liquidity, profitability, leverage, efficiency, financial", "Difficulty": "Medium"},
    {"Job_Title": "Financial Analyst", "Question": "What tools do you use for financial analysis?", "Ideal_Answer_Keywords": "Excel, Bloomberg, SAP, financial, tools, software", "Difficulty": "Easy"},
    {"Job_Title": "Financial Analyst", "Question": "How do you create financial forecasts?", "Ideal_Answer_Keywords": "forecast, projection, assumptions, historical, trends, analysis", "Difficulty": "Medium"},
    {"Job_Title": "Financial Analyst", "Question": "What is working capital management?", "Ideal_Answer_Keywords": "working capital, current assets, liabilities, liquidity, operations", "Difficulty": "Medium"},
    {"Job_Title": "Financial Analyst", "Question": "How do you stay updated with financial regulations?", "Ideal_Answer_Keywords": "regulations, compliance, updates, research, standards, learning", "Difficulty": "Easy"},
    
    # Product Manager (10 questions)
    {"Job_Title": "Product Manager", "Question": "How do you prioritize product features?", "Ideal_Answer_Keywords": "prioritization, roadmap, value, impact, resources, framework", "Difficulty": "Medium"},
    {"Job_Title": "Product Manager", "Question": "Explain the product development lifecycle", "Ideal_Answer_Keywords": "lifecycle, ideation, development, launch, iteration, feedback", "Difficulty": "Medium"},
    {"Job_Title": "Product Manager", "Question": "How do you gather and analyze user feedback?", "Ideal_Answer_Keywords": "feedback, user research, surveys, interviews, data, insights", "Difficulty": "Medium"},
    {"Job_Title": "Product Manager", "Question": "What is a product roadmap and how do you create one?", "Ideal_Answer_Keywords": "roadmap, strategy, timeline, features, stakeholder, vision", "Difficulty": "Medium"},
    {"Job_Title": "Product Manager", "Question": "How do you define product success metrics?", "Ideal_Answer_Keywords": "metrics, KPI, success, measurement, goals, analytics", "Difficulty": "Medium"},
    {"Job_Title": "Product Manager", "Question": "Explain the concept of MVP", "Ideal_Answer_Keywords": "MVP, minimum viable product, testing, iteration, validation", "Difficulty": "Easy"},
    {"Job_Title": "Product Manager", "Question": "How do you work with engineering and design teams?", "Ideal_Answer_Keywords": "collaboration, communication, cross-functional, alignment, agile", "Difficulty": "Medium"},
    {"Job_Title": "Product Manager", "Question": "What frameworks do you use for product management?", "Ideal_Answer_Keywords": "framework, OKR, RICE, Kano, prioritization, strategy", "Difficulty": "Hard"},
    {"Job_Title": "Product Manager", "Question": "How do you handle competing stakeholder demands?", "Ideal_Answer_Keywords": "stakeholder, negotiation, trade-offs, communication, alignment", "Difficulty": "Hard"},
    {"Job_Title": "Product Manager", "Question": "Describe a product you launched and its impact", "Ideal_Answer_Keywords": "launch, product, impact, metrics, success, learnings", "Difficulty": "Medium"},
    
    # SEO Specialist (10 questions)
    {"Job_Title": "SEO Specialist", "Question": "What is on-page SEO?", "Ideal_Answer_Keywords": "on-page, SEO, meta tags, content, keywords, optimization", "Difficulty": "Easy"},
    {"Job_Title": "SEO Specialist", "Question": "Explain off-page SEO strategies", "Ideal_Answer_Keywords": "off-page, backlinks, link building, authority, domain, social", "Difficulty": "Medium"},
    {"Job_Title": "SEO Specialist", "Question": "How do you conduct an SEO audit?", "Ideal_Answer_Keywords": "audit, technical, content, analysis, tools, recommendations", "Difficulty": "Medium"},
    {"Job_Title": "SEO Specialist", "Question": "What are Google algorithm updates and how do you adapt?", "Ideal_Answer_Keywords": "algorithm, updates, Penguin, Panda, adapt, best practices", "Difficulty": "Medium"},
    {"Job_Title": "SEO Specialist", "Question": "How do you perform keyword research?", "Ideal_Answer_Keywords": "keyword, research, volume, competition, intent, tools", "Difficulty": "Easy"},
    {"Job_Title": "SEO Specialist", "Question": "What is technical SEO?", "Ideal_Answer_Keywords": "technical, site speed, crawling, indexing, schema, structure", "Difficulty": "Hard"},
    {"Job_Title": "SEO Specialist", "Question": "How do you measure SEO success?", "Ideal_Answer_Keywords": "metrics, traffic, ranking, conversion, analytics, ROI", "Difficulty": "Medium"},
    {"Job_Title": "SEO Specialist", "Question": "What tools do you use for SEO?", "Ideal_Answer_Keywords": "tools, Google Analytics, Search Console, Ahrefs, SEMrush", "Difficulty": "Easy"},
    {"Job_Title": "SEO Specialist", "Question": "Explain the importance of mobile SEO", "Ideal_Answer_Keywords": "mobile, responsive, mobile-first, indexing, user experience", "Difficulty": "Medium"},
    {"Job_Title": "SEO Specialist", "Question": "How do you optimize content for voice search?", "Ideal_Answer_Keywords": "voice search, conversational, featured snippets, questions, natural", "Difficulty": "Hard"},
    
    # Social Media Manager (10 questions)
    {"Job_Title": "Social Media Manager", "Question": "What social media platforms do you specialize in?", "Ideal_Answer_Keywords": "platforms, Facebook, Instagram, Twitter, LinkedIn, TikTok", "Difficulty": "Easy"},
    {"Job_Title": "Social Media Manager", "Question": "How do you create a social media strategy?", "Ideal_Answer_Keywords": "strategy, goals, audience, content, calendar, metrics", "Difficulty": "Medium"},
    {"Job_Title": "Social Media Manager", "Question": "How do you handle negative comments or a social media crisis?", "Ideal_Answer_Keywords": "crisis, response, professional, empathy, resolution, reputation", "Difficulty": "Medium"},
    {"Job_Title": "Social Media Manager", "Question": "What metrics do you track for social media success?", "Ideal_Answer_Keywords": "metrics, engagement, reach, impressions, conversion, ROI", "Difficulty": "Medium"},
    {"Job_Title": "Social Media Manager", "Question": "How do you increase social media engagement?", "Ideal_Answer_Keywords": "engagement, content, community, interaction, timing, hashtags", "Difficulty": "Easy"},
    {"Job_Title": "Social Media Manager", "Question": "What tools do you use for social media management?", "Ideal_Answer_Keywords": "tools, Hootsuite, Buffer, Sprout Social, scheduling, analytics", "Difficulty": "Easy"},
    {"Job_Title": "Social Media Manager", "Question": "How do you stay updated with social media trends?", "Ideal_Answer_Keywords": "trends, research, platforms, learning, experimentation, industry", "Difficulty": "Easy"},
    {"Job_Title": "Social Media Manager", "Question": "Explain the concept of social listening", "Ideal_Answer_Keywords": "social listening, monitoring, sentiment, brand, feedback, insights", "Difficulty": "Medium"},
    {"Job_Title": "Social Media Manager", "Question": "How do you create engaging visual content?", "Ideal_Answer_Keywords": "visual, content, design, video, images, storytelling, Canva", "Difficulty": "Easy"},
    {"Job_Title": "Social Media Manager", "Question": "Describe a successful social media campaign you managed", "Ideal_Answer_Keywords": "campaign, strategy, results, engagement, metrics, success", "Difficulty": "Medium"},
    
    # Blockchain Developer (10 questions)
    {"Job_Title": "Blockchain Developer", "Question": "Explain how blockchain technology works", "Ideal_Answer_Keywords": "blockchain, distributed, ledger, blocks, consensus, immutable", "Difficulty": "Medium"},
    {"Job_Title": "Blockchain Developer", "Question": "What is a smart contract?", "Ideal_Answer_Keywords": "smart contract, Ethereum, Solidity, automated, decentralized, code", "Difficulty": "Medium"},
    {"Job_Title": "Blockchain Developer", "Question": "What consensus mechanisms are you familiar with?", "Ideal_Answer_Keywords": "consensus, proof of work, proof of stake, Byzantine, validation", "Difficulty": "Hard"},
    {"Job_Title": "Blockchain Developer", "Question": "How do you ensure security in blockchain applications?", "Ideal_Answer_Keywords": "security, cryptography, auditing, vulnerabilities, best practices", "Difficulty": "Hard"},
    {"Job_Title": "Blockchain Developer", "Question": "What is the difference between public and private blockchains?", "Ideal_Answer_Keywords": "public, private, permissionless, permissioned, access, use case", "Difficulty": "Medium"},
    {"Job_Title": "Blockchain Developer", "Question": "Explain cryptocurrency and tokens", "Ideal_Answer_Keywords": "cryptocurrency, tokens, Bitcoin, Ethereum, ERC-20, utility", "Difficulty": "Easy"},
    {"Job_Title": "Blockchain Developer", "Question": "What development tools do you use?", "Ideal_Answer_Keywords": "tools, Truffle, Hardhat, Remix, Web3, development", "Difficulty": "Easy"},
    {"Job_Title": "Blockchain Developer", "Question": "How do you handle scalability in blockchain?", "Ideal_Answer_Keywords": "scalability, layer 2, sharding, throughput, performance", "Difficulty": "Hard"},
    {"Job_Title": "Blockchain Developer", "Question": "What are NFTs and how do they work?", "Ideal_Answer_Keywords": "NFT, non-fungible, token, unique, digital, ownership", "Difficulty": "Medium"},
    {"Job_Title": "Blockchain Developer", "Question": "Describe a blockchain project you worked on", "Ideal_Answer_Keywords": "project, implementation, challenges, technology, outcome, experience", "Difficulty": "Medium"},
    
    # Customer Support Executive (10 questions)
    {"Job_Title": "Customer Support Executive", "Question": "How do you handle difficult customers?", "Ideal_Answer_Keywords": "difficult, patience, empathy, resolution, professional, calm", "Difficulty": "Medium"},
    {"Job_Title": "Customer Support Executive", "Question": "What is your approach to resolving customer complaints?", "Ideal_Answer_Keywords": "complaint, listen, understand, solution, follow-up, satisfaction", "Difficulty": "Easy"},
    {"Job_Title": "Customer Support Executive", "Question": "How do you prioritize multiple customer requests?", "Ideal_Answer_Keywords": "prioritization, urgency, impact, organization, time management", "Difficulty": "Medium"},
    {"Job_Title": "Customer Support Executive", "Question": "What customer support tools have you used?", "Ideal_Answer_Keywords": "tools, Zendesk, Freshdesk, CRM, ticketing, helpdesk", "Difficulty": "Easy"},
    {"Job_Title": "Customer Support Executive", "Question": "How do you measure customer satisfaction?", "Ideal_Answer_Keywords": "satisfaction, CSAT, NPS, feedback, surveys, metrics", "Difficulty": "Medium"},
    {"Job_Title": "Customer Support Executive", "Question": "Describe a time when you exceeded customer expectations", "Ideal_Answer_Keywords": "exceed, exceptional, service, satisfaction, example, impact", "Difficulty": "Easy"},
    {"Job_Title": "Customer Support Executive", "Question": "How do you stay calm under pressure?", "Ideal_Answer_Keywords": "pressure, composure, stress management, focus, techniques", "Difficulty": "Easy"},
    {"Job_Title": "Customer Support Executive", "Question": "What is your communication style with customers?", "Ideal_Answer_Keywords": "communication, clear, friendly, professional, empathy, listening", "Difficulty": "Easy"},
    {"Job_Title": "Customer Support Executive", "Question": "How do you handle escalations?", "Ideal_Answer_Keywords": "escalation, procedure, supervisor, resolution, documentation", "Difficulty": "Medium"},
    {"Job_Title": "Customer Support Executive", "Question": "Why is customer retention important?", "Ideal_Answer_Keywords": "retention, loyalty, lifetime value, satisfaction, business, growth", "Difficulty": "Easy"},
    
    # Operations Manager (10 questions)
    {"Job_Title": "Operations Manager", "Question": "How do you improve operational efficiency?", "Ideal_Answer_Keywords": "efficiency, process, optimization, lean, continuous improvement", "Difficulty": "Medium"},
    {"Job_Title": "Operations Manager", "Question": "What is your experience with supply chain management?", "Ideal_Answer_Keywords": "supply chain, logistics, inventory, procurement, vendors", "Difficulty": "Medium"},
    {"Job_Title": "Operations Manager", "Question": "How do you manage operational budgets?", "Ideal_Answer_Keywords": "budget, cost control, forecasting, variance, resources", "Difficulty": "Medium"},
    {"Job_Title": "Operations Manager", "Question": "Explain Six Sigma or Lean methodologies", "Ideal_Answer_Keywords": "Six Sigma, Lean, DMAIC, waste, quality, improvement", "Difficulty": "Hard"},
    {"Job_Title": "Operations Manager", "Question": "How do you handle operational crises?", "Ideal_Answer_Keywords": "crisis, contingency, decision-making, communication, resolution", "Difficulty": "Hard"},
    {"Job_Title": "Operations Manager", "Question": "What KPIs do you track for operations?", "Ideal_Answer_Keywords": "KPI, metrics, performance, efficiency, productivity, quality", "Difficulty": "Medium"},
    {"Job_Title": "Operations Manager", "Question": "How do you manage and motivate your team?", "Ideal_Answer_Keywords": "leadership, motivation, team, communication, development, culture", "Difficulty": "Easy"},
    {"Job_Title": "Operations Manager", "Question": "What tools do you use for operations management?", "Ideal_Answer_Keywords": "tools, ERP, project management, analytics, automation", "Difficulty": "Easy"},
    {"Job_Title": "Operations Manager", "Question": "How do you ensure quality control?", "Ideal_Answer_Keywords": "quality, control, standards, inspection, testing, compliance", "Difficulty": "Medium"},
    {"Job_Title": "Operations Manager", "Question": "Describe a process improvement initiative you led", "Ideal_Answer_Keywords": "improvement, initiative, process, results, implementation, impact", "Difficulty": "Medium"},
    
    # E-commerce Manager (10 questions)
    {"Job_Title": "E-commerce Manager", "Question": "What e-commerce platforms have you worked with?", "Ideal_Answer_Keywords": "platform, Shopify, WooCommerce, Magento, Amazon, e-commerce", "Difficulty": "Easy"},
    {"Job_Title": "E-commerce Manager", "Question": "How do you optimize conversion rates?", "Ideal_Answer_Keywords": "conversion, optimization, CRO, testing, UX, funnel", "Difficulty": "Medium"},
    {"Job_Title": "E-commerce Manager", "Question": "Explain your approach to inventory management", "Ideal_Answer_Keywords": "inventory, stock, management, forecasting, SKU, supply", "Difficulty": "Medium"},
    {"Job_Title": "E-commerce Manager", "Question": "How do you handle customer acquisition and retention?", "Ideal_Answer_Keywords": "acquisition, retention, marketing, loyalty, CAC, LTV", "Difficulty": "Medium"},
    {"Job_Title": "E-commerce Manager", "Question": "What metrics do you track for e-commerce success?", "Ideal_Answer_Keywords": "metrics, revenue, conversion, AOV, cart abandonment, ROI", "Difficulty": "Medium"},
    {"Job_Title": "E-commerce Manager", "Question": "How do you improve user experience on e-commerce sites?", "Ideal_Answer_Keywords": "UX, navigation, checkout, mobile, speed, personalization", "Difficulty": "Medium"},
    {"Job_Title": "E-commerce Manager", "Question": "What is your strategy for product listings and descriptions?", "Ideal_Answer_Keywords": "product, listing, SEO, description, images, optimization", "Difficulty": "Easy"},
    {"Job_Title": "E-commerce Manager", "Question": "How do you manage payment gateways and security?", "Ideal_Answer_Keywords": "payment, gateway, security, PCI, fraud, encryption", "Difficulty": "Medium"},
    {"Job_Title": "E-commerce Manager", "Question": "Explain your email marketing strategy for e-commerce", "Ideal_Answer_Keywords": "email, marketing, automation, segmentation, campaigns, retention", "Difficulty": "Medium"},
    {"Job_Title": "E-commerce Manager", "Question": "How do you analyze and use customer data?", "Ideal_Answer_Keywords": "data, analytics, customer behavior, insights, personalization", "Difficulty": "Hard"},
    
    # AI Researcher (10 questions)
    {"Job_Title": "AI Researcher", "Question": "What areas of AI research are you most interested in?", "Ideal_Answer_Keywords": "research, NLP, computer vision, reinforcement learning, GANs", "Difficulty": "Easy"}
]

# File name
file_name = "interview_questions_dataset.csv"

# Writing to CSV
with open(file_name, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=["Job_Title", "Question", "Ideal_Answer_Keywords", "Difficulty"])
    writer.writeheader()  # Write the header row
    writer.writerows(dataset)  # Write the data rows

print(f"CSV file '{file_name}' created successfully!")
