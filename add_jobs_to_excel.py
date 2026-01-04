import pandas as pd
from datetime import datetime

# Read existing Excel file
excel_path = '/mnt/user-data/uploads/Job_Applications_Tracker.xlsx'
df = pd.read_excel(excel_path)

# Today's date
today = datetime.now().strftime('%Y-%m-%d')

# Jobs to add (based on search results)
jobs = [
    {
        'Company': 'Amazon',
        'Position': 'Software Development Engineer Internship - Summer 2026',
        'Link': 'https://www.amazon.jobs/en/jobs/3116034/software-development-engineer-internship-summer-2026-canada',
        'Location': 'Vancouver, BC | Toronto, ON | Multiple Canada',
        'Salary': '$43.13-$72.02/hour',
        'Tech Stack': 'General SDE (C++, Java, Python)',
        'Experience Required': '0 years (Internship, grad date Oct 2026-Sep 2029)',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 9,
        'Status': 'Not Applied',
        'Notes': 'Internship - 12 weeks, 40hrs/week. Multiple Canadian locations. Excellent fit for backend/systems.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Amazon',
        'Position': 'Robotics - Software Development Engineer Intern - 2026',
        'Link': 'https://www.amazon.jobs/en/jobs/3136815/robotics-software-development-engineer-intern-2026-toronto',
        'Location': 'Toronto, ON',
        'Salary': 'Not specified',
        'Tech Stack': 'Robotics, C++, Systems',
        'Experience Required': '0 years (Internship)',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 9,
        'Status': 'Not Applied',
        'Notes': 'Robotics team - great for systems/backend work. Summer and spring/fall co-op available.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Amazon',
        'Position': 'Jr. Software Development Engineer - Vancouver',
        'Link': 'https://www.amazon.jobs/jp/jobs/2630901/jr-software-development-engineer-vancouver-jr-developer-program',
        'Location': 'Vancouver, BC',
        'Salary': 'Not specified',
        'Tech Stack': 'General SDE',
        'Experience Required': '0-1 years (Jr. Developer Program)',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 9,
        'Status': 'Not Applied',
        'Notes': 'Year-round program: 16hrs/week during school, 40hrs/week in summer. Vancouver location.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'EA (Electronic Arts)',
        'Position': 'EA SPORTS Academy - Software Engineer',
        'Link': 'https://ca.indeed.com/viewjob?jk=18b45e9c4d6de6dd',
        'Location': 'Vancouver (Burnaby), BC',
        'Salary': '$145,524 (avg for senior)',
        'Tech Stack': 'C/C++, Unreal Engine',
        'Experience Required': '0 years (New Grad, grad date Dec 2024-May 2026)',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 10,
        'Status': 'Not Applied',
        'Notes': 'NEW GRAD 2026! Start May 28, 2026. Gaming + C++ focus. Excellent backend/systems match. Full-time with first year guided learning.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Shopify',
        'Position': 'Canada Internship Engineering - Summer 2026',
        'Link': 'https://www.shopify.com/careers/canada-internship-engineering-summer-2026_93b173b5-89d9-4b70-a3ef-48e861dfc45e',
        'Location': 'Toronto, ON (in-office 3 days/week)',
        'Salary': 'CA$106K+ (L4 new grad full-time)',
        'Tech Stack': 'Ruby, React, Node.js, GraphQL',
        'Experience Required': '0 years (Internship)',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Full Stack',
        'Fit Score': 7,
        'Status': 'Not Applied',
        'Notes': 'Internship - may lead to full-time. Tech stack includes Ruby (which you don\'t have). But great Canadian company.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Shopify',
        'Position': 'Dev Degree 2026',
        'Link': 'https://www.shopify.com/careers/dev-degree-2026_33e2f108-6e1f-4a6c-8f3a-ad4895550729',
        'Location': 'Toronto, ON | Ottawa, ON',
        'Salary': 'CA$106K+ (L4 new grad)',
        'Tech Stack': 'Ruby, React, Node.js',
        'Experience Required': '0 years (Student program)',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Full Stack',
        'Fit Score': 6,
        'Status': 'Not Applied',
        'Notes': 'Dev Degree program - work + study. Requires Ruby which you don\'t have. Full-stack focus.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Stripe',
        'Position': 'Software Engineer, New Grad',
        'Link': 'https://stripe.com/jobs/listing/software-engineer-new-grad/7206505',
        'Location': 'Toronto, ON',
        'Salary': 'CA$225K+ (L1 total comp)',
        'Tech Stack': 'Java, Ruby, JavaScript, Scala, Go',
        'Experience Required': '0 years (New Grad, degree by summer 2026)',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 8,
        'Status': 'Not Applied',
        'Notes': 'NEW GRAD 2026! Excellent salary. Uses Java (which you know). Backend-focused. Ruby required but willing to learn.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Epic Games',
        'Position': 'Backend Engineer',
        'Link': 'https://www.epicgames.com/site/en-US/careers/jobs',
        'Location': 'Vancouver, BC',
        'Salary': 'Not specified',
        'Tech Stack': 'C++, Unreal Engine 5, microservices',
        'Experience Required': '2-4 years (may accept less)',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 9,
        'Status': 'Not Applied',
        'Notes': 'Gaming + C++ + Backend services. Perfect tech stack match. May be stretch on experience but worth applying.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Unity Technologies',
        'Position': 'Staff Backend Developer - Unity Ads',
        'Link': 'https://careers.unity.com/',
        'Location': 'Remote, Canada',
        'Salary': 'Not specified',
        'Tech Stack': 'Backend, distributed systems',
        'Experience Required': '5+ years (Staff level)',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 4,
        'Status': 'Not Applied',
        'Notes': 'Staff level - requires 5+ years. Likely too senior but Remote Canada is good. Skip unless desperate.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Hootsuite',
        'Position': 'Software Developer, Mobile Backend',
        'Link': 'https://careers.hootsuite.com/global/en/job/1517223/Software-Developer-Mobile-Backend',
        'Location': 'Vancouver, BC',
        'Salary': 'CA$80,700-$113,100',
        'Tech Stack': 'Java/Scala, Golang, JavaScript + React, Docker, Kubernetes, MySQL',
        'Experience Required': '2-3 years (Intermediate)',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 7,
        'Status': 'Not Applied',
        'Notes': 'Intermediate level. Java/Scala match your skills. Mobile backend - good fit. May be slight stretch on experience.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Hootsuite',
        'Position': 'Intermediate Software Developer, Backend',
        'Link': 'https://careers.hootsuite.com/',
        'Location': 'Vancouver, BC | Toronto, ON | Remote',
        'Salary': 'CA$80,700-$113,100',
        'Tech Stack': 'Java/Scala, Golang, MySQL, Mongo',
        'Experience Required': '2-3 years',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 7,
        'Status': 'Not Applied',
        'Notes': 'Backend focus. Java/Scala/Golang. Good match. Intermediate level but worth applying with 2 years experience.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Hootsuite',
        'Position': 'Co-Op/Intern, Software Development - Winter 2026',
        'Link': 'https://careers.hootsuite.com/job/?gh_jid=7387060',
        'Location': 'Vancouver, BC',
        'Salary': 'Not specified',
        'Tech Stack': 'Java, Scala, Golang, React',
        'Experience Required': '0 years (Co-op/Intern)',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 8,
        'Status': 'Not Applied',
        'Notes': 'Co-op for Winter 2026. Great Vancouver company. Tech stack matches well.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Clio',
        'Position': 'Software Developer',
        'Link': 'https://www.clio.com/about/careers/search/',
        'Location': 'Burnaby, BC | Toronto, ON | Calgary, AB',
        'Salary': 'CA$110,200-$149,000',
        'Tech Stack': 'Backend, Full-stack',
        'Experience Required': '2-3 years',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 7,
        'Status': 'Not Applied',
        'Notes': 'Hybrid work (2 days/week in office). Burnaby HQ. Good salary range. Canadian legal tech company.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Wealthsimple',
        'Position': 'Intern, Software Development - Winter 2026',
        'Link': 'https://jobs.lever.co/wealthsimple/68ac674e-0e51-4d0e-8ce3-3d23e1768e48',
        'Location': 'Toronto, ON',
        'Salary': 'CA$133K-$284K (SWE full-time range)',
        'Tech Stack': 'Ruby on Rails, Java/Kotlin, React, AWS',
        'Experience Required': '0 years (Internship)',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Full Stack',
        'Fit Score': 7,
        'Status': 'Not Applied',
        'Notes': 'Internship Winter 2026. Canadian fintech. Ruby on Rails (don\'t have) but Java/Kotlin (have Java). Hybrid work.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Microsoft',
        'Position': 'Software Engineering IC3',
        'Link': 'https://careers.microsoft.com/v2/global/en/locations/vancouver.html',
        'Location': 'Vancouver, BC',
        'Salary': 'CA$85,000-$166,800',
        'Tech Stack': 'C++, C#, Python, Azure',
        'Experience Required': '2+ years',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 8,
        'Status': 'Not Applied',
        'Notes': 'IC3 entry level at Microsoft. Vancouver office. Good salary range. C++ experience matches. Check careers page for specific openings.',
        'Date Found': today,
        'Date Applied': ''
    },
    {
        'Company': 'Apple',
        'Position': 'Backend Java Engineer - App Store Connect',
        'Link': 'https://jobs.apple.com/en-ca/search?location=vancouver-VAC',
        'Location': 'Vancouver, BC',
        'Salary': 'CA$223K-$355K (total comp)',
        'Tech Stack': 'Java, Backend, distributed systems',
        'Experience Required': '3+ years',
        'Visa Sponsorship': 'Unknown',
        'Resume Type': 'Software Engineer',
        'Fit Score': 8,
        'Status': 'Not Applied',
        'Notes': 'Backend Java - perfect match for skills. Apple Vancouver. May be stretch on experience but excellent opportunity. Check Apple jobs page.',
        'Date Found': today,
        'Date Applied': ''
    }
]

# Add jobs to DataFrame
new_jobs_df = pd.DataFrame(jobs)
df = pd.concat([df, new_jobs_df], ignore_index=True)

# Save back to Excel
df.to_excel(excel_path, index=False, engine='openpyxl')

print(f"Successfully added {len(jobs)} jobs to the tracker!")
print(f"Total jobs in tracker: {len(df)}")
print(f"\nJobs by Fit Score:")
print(df['Fit Score'].value_counts().sort_index(ascending=False))
print(f"\nJobs by Company:")
print(df['Company'].value_counts())
