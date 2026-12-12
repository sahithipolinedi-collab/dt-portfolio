<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Sahithi | Personal Portfolio</title>

    <style>

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', sans-serif;
            scroll-behavior: smooth;
        }

        body {
            background: #080812;
            color: white;
        }

        /* NAVIGATION BAR */

        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 22px 8%;
            background: #101020;
            position: sticky;
            top: 0;
            z-index: 100;
            border-bottom: 1px solid #292943;
        }

        .logo {
            font-size: 28px;
            font-weight: bold;
            color: #b58cff;
            letter-spacing: 3px;
        }

        nav ul {
            display: flex;
            list-style: none;
            gap: 30px;
        }

        nav ul li a {
            text-decoration: none;
            color: white;
            font-size: 15px;
            transition: 0.3s;
        }

        nav ul li a:hover {
            color: #b58cff;
        }

        /* HOME SECTION */

        .hero {
            min-height: 90vh;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 80px 10%;
            background:
                radial-gradient(circle at 80% 40%,
                #302052 0%, #080812 55%);
        }

        .hero-content {
            max-width: 650px;
        }

        .hero-content h3 {
            color: #b58cff;
            font-size: 22px;
            margin-bottom: 15px;
        }

        .hero-content h1 {
            font-size: 65px;
            margin-bottom: 15px;
        }

        .hero-content h1 span {
            color: #b58cff;
        }

        .hero-content h2 {
            font-size: 27px;
            margin-bottom: 20px;
            color: #d6c5ff;
        }

        .hero-content p {
            color: #aaaabd;
            line-height: 1.8;
            font-size: 17px;
            margin-bottom: 30px;
        }

        .btn {
            display: inline-block;
            padding: 13px 30px;
            background: #a477f5;
            color: #080812;
            text-decoration: none;
            font-weight: bold;
            border-radius: 30px;
            transition: 0.3s;
        }

        .btn:hover {
            background: white;
            transform: translateY(-5px);
            box-shadow: 0 0 20px #a477f5;
        }

        .hero-circle {
            width: 300px;
            height: 300px;
            border: 3px solid #b58cff;
            border-radius: 50%;
            display: flex;
            justify-content: center;
            align-items: center;
            font-size: 100px;
            color: #b58cff;
            box-shadow: 0 0 50px #7044b5;
        }

        /* COMMON SECTION */

        section {
            padding: 90px 10%;
        }

        .section-title {
            text-align: center;
            font-size: 38px;
            margin-bottom: 50px;
        }

        .section-title span {
            color: #b58cff;
        }

        /* ABOUT SECTION */

        .about {
            background: #101020;
        }

        .about-content {
            max-width: 850px;
            margin: auto;
            text-align: center;
        }

        .about-content p {
            font-size: 17px;
            line-height: 2;
            color: #b8b8ca;
        }

        /* SKILLS SECTION */

        .skills-container {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 25px;
        }

        .skill-card {
            background: #151528;
            padding: 40px 25px;
            text-align: center;
            border: 1px solid #292943;
            border-radius: 15px;
            transition: 0.3s;
        }

        .skill-card:hover {
            transform: translateY(-10px);
            border-color: #b58cff;
            box-shadow: 0 0 20px #39245c;
        }

        .skill-card h3 {
            color: #c5a5ff;
            margin-bottom: 15px;
            font-size: 23px;
        }

        .skill-card p {
            color: #aaaabd;
            line-height: 1.8;
        }

        /* PROJECT SECTION */

        .projects {
            background: #101020;
        }

        .project-container {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 25px;
        }

        .project-card {
            background: #19192d;
            padding: 30px;
            border-radius: 15px;
            border: 1px solid #30304a;
            transition: 0.3s;
        }

        .project-card:hover {
            transform: translateY(-8px);
            border-color: #b58cff;
        }

        .project-card h3 {
            color: #b58cff;
            margin-bottom: 15px;
        }

        .project-card p {
            color: #b8b8ca;
            line-height: 1.7;
        }

        /* EDUCATION SECTION */

        .education-box {
            max-width: 700px;
            margin: auto;
            padding: 30px;
            background: #17172b;
            border-left: 4px solid #b58cff;
            border-radius: 10px;
        }

        .education-box h3 {
            color: #c5a5ff;
            margin-bottom: 12px;
        }

        .education-box p {
            color: #b8b8ca;
            line-height: 1.8;
        }

        /* CONTACT SECTION */

        .contact {
            background: #101020;
            text-align: center;
        }

        .contact p {
            color: #b8b8ca;
            margin: 15px 0;
            font-size: 17px;
        }

        /* FOOTER */

        footer {
            background: #07070e;
            padding: 25px;
            text-align: center;
            color: #85859b;
            border-top: 1px solid #292943;
        }

        footer span {
            color: #b58cff;
        }

        /* RESPONSIVE DESIGN */

        @media(max-width: 850px) {

            nav {
                flex-direction: column;
                gap: 20px;
            }

            nav ul {
                gap: 15px;
                flex-wrap: wrap;
                justify-content: center;
            }

            .hero {
                flex-direction: column-reverse;
                text-align: center;
                gap: 50px;
            }

            .hero-content h1 {
                font-size: 45px;
            }

            .hero-circle {
                width: 220px;
                height: 220px;
                font-size: 75px;
            }

            .skills-container,
            .project-container {
                grid-template-columns: 1fr;
            }
        }

    </style>

</head>

<body>

    <!-- NAVIGATION BAR -->

    <nav>

        <div class="logo">SAHITHI.</div>

        <ul>
            <li><a href="#home">Home</a></li>
            <li><a href="#about">About</a></li>
            <li><a href="#skills">Skills</a></li>
            <li><a href="#projects">Projects</a></li>
            <li><a href="#education">Education</a></li>
            <li><a href="#contact">Contact</a></li>
        </ul>

    </nav>


    <!-- HOME SECTION -->

    <section class="hero" id="home">

        <div class="hero-content">

            <h3>HELLO, WELCOME TO MY WORLD!</h3>

            <h1>I'm <span>Sahithi</span></h1>

            <h2>Future IT Professional</h2>

            <p>
                A passionate technology enthusiast who loves exploring
                creativity, programming and innovation.

                I believe in learning new things, building creative ideas
                and turning dreams into reality.
            </p>

            <a href="#about" class="btn">
                Explore My Portfolio
            </a>

        </div>

        <div class="hero-circle">
            S
        </div>

    </section>


    <!-- ABOUT SECTION -->

    <section class="about" id="about">

        <h2 class="section-title">
            About <span>Me</span>
        </h2>

        <div class="about-content">

            <p>
                Hello! I'm Sahithi, an enthusiastic Information Technology
                student with a passion for technology and creativity.

                I enjoy learning Python programming, developing websites
                and exploring the exciting world of Generative Artificial
                Intelligence.

                My goal is to continuously improve my technical skills,
                gain practical experience and become a successful
                professional in the IT industry.
            </p>

        </div>

    </section>


    <!-- SKILLS SECTION -->

    <section id="skills">

        <h2 class="section-title">
            My <span>Technical Skills</span>
        </h2>

        <div class="skills-container">

            <div class="skill-card">

                <h3>Python</h3>

                <p>
                    Passionate about Python programming, logical thinking,
                    problem-solving and developing programming solutions.
                </p>

            </div>

            <div class="skill-card">

                <h3>Web Development</h3>

                <p>
                    Interested in creating attractive, modern and responsive
                    websites using HTML5 and CSS3.
                </p>

            </div>

            <div class="skill-card">

                <h3>Generative AI</h3>

                <p>
                    Exploring Generative AI, AI-powered tools,
                    prompt engineering and creative AI applications.
                </p>

            </div>

        </div>

    </section>


    <!-- PROJECTS SECTION -->

    <section class="projects" id="projects">

        <h2 class="section-title">
            My <span>Projects</span>
        </h2>

        <div class="project-container">

            <div class="project-card">

                <h3>Personal Portfolio</h3>

                <p>
                    A professional personal website created using
                    HTML and CSS to showcase my skills and achievements.
                </p>

            </div>

            <div class="project-card">

                <h3>College Event Website</h3>

                <p>
                    A creative website concept designed to display
                    college events, schedules and student activities.
                </p>

            </div>

            <div class="project-card">

                <h3>AI Innovation</h3>

                <p>
                    Exploring Artificial Intelligence and its
                    applications in modern technology.
                </p>

            </div>

        </div>

    </section>


    <!-- EDUCATION SECTION -->

    <section id="education">

        <h2 class="section-title">
            My <span>Education</span>
        </h2>

        <div class="education-box">

            <h3>Bachelor of Technology (B.Tech)</h3>

            <p>
                <strong>Branch:</strong>
                Information Technology
            </p>

            <p>
                <strong>College:</strong>
                NRI University
            </p>

            <p>
                <strong>Status:</strong>
                Currently Pursuing
            </p>

        </div>

    </section>


    <!-- CONTACT SECTION -->

    <section class="contact" id="contact">

        <h2 class="section-title">
            Contact <span>Me</span>
        </h2>

        <p>
            Have an idea or opportunity? Let's connect!
        </p>

        <p>
            <strong>Name:</strong> Sahithi
        </p>

        <p>
            <strong>Email:</strong> sahithi@gmail.com
        </p>

        <p>
            <strong>Location:</strong> India
        </p>

        <a href="mailto:sahithi@gmail.com" class="btn">
            Send Me an Email
        </a>

    </section>


    <!-- FOOTER -->

    <footer>

        <p>
            © 2026 <span>Sahithi</span>. All Rights Reserved.
        </p>

        <p>
            Designed with Creativity and Passion.
        </p>

    </footer>

</body>

</html>
