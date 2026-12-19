\# QA Lead Reflection Input — KaHood Tracker



\*\*Name:\*\* Muhammad Aliff Hazran bin Zaidi  

\*\*Role:\*\* QA Lead  

\*\*Date:\*\* 17 December 2026



\## Pipeline and Testing Reflection (\~150 words)



As QA Lead for KaHood Tracker, I was responsible for building the GitHub Actions CI pipeline, writing test cases, and verifying changes on the develop branch. Setting up the pipeline was challenging — the initial workflow failed because the database schema had not yet merged, and later because MySQL was not ready when scripts ran. These failures became valuable evidence of the pipeline catching real problems. Once the Lead Developer fixed the MySQL TCP readiness issue, the workflow turned green and continued to pass on subsequent merges.



For testing, I wrote 34 test cases covering functional, non-functional, and data requirements, and ran automated syntax checks (75 PHP files passed). I learned that SCM requires more than code — it demands traceability, review, and verification. The regression log and test results templates now provide structured evidence for every change. Moving forward, I would add automated functional tests to complement manual verification, and I would insist on earlier baseline freezing to avoid testing delays.



\*\*Word count:\*\* \~150 words

