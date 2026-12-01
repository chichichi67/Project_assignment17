# Template Documentation and Data Management Plan
Meredith C. Schuman
Remember, data include metadata!

## Where do I store my files?
- How and where are my files backed up and archived? 
On my local harddrive and online on the GitHub repository (synchronize changes).
- How do you ensure that files are never without a backup?
Good practice to commit changes every once in a while or at least after every working session. Synchronize changes to online GitHub repository. 
- How do you ensure that there are back-ups and an archive over the longer term?
Keep my GitHub login and account active. Or make the repository publically available. 
- How do you implement version control? https://git-scm.com/book/ms/v2/Getting-Started-About-Version-Control
I worked in the main branch this time, since I was the only developer. However, next time, I should create a working branch, so potentially other developers can collaborate and different versions can be stored. 

## How are my processes documented?
- Where do you document your / the project’s “data story” so that others can understand? This includes motivation and reasoning, scope, research questions, hypotheses, tests, and essential references and input (appropriately credited and cited).
In a word document. However this is not accessible to everyone (licence needed). All the references should be given ad also the repository where the data is retreived.
- Where do you document any required permission to use or share data and other materials?
- Where do you document your exact protocols including all required materials and their sources, models, serial numbers, etc.? (Even if you use “the same” protocol, it might be slightly changed in each case to accommodate specific aspects of the samples or dataset, or you might use a different instrument, etc.)
Metadata should be in the same repository as the data itself. 

## How are the integrity and traceability of my data and analyses ensured?
- How do you ensure explicit and reproducible data curation and analysis (ideally using well-documented scripts including environment(s))?
- How do you ensure the integrity of your raw data, i.e., that raw data are not modified?
always make copies of the raw data while modifying it. 
- How do you make clear which is the current version, which are the raw data, which stage of processing is which, and so on?
no... also if python or git version changes, I am not sure if the code will still work. 
- When and how do others check your work for mistakes?
Debug function, but not revised by another human. It is important to check if other people understand the workflow, directory and data retreival before publishing. 
- When and how do you check whether someone else can reproduce your work?
Ask colleagues to reproduce it. Work in teams and then compare the results > are they the same ? 

## How do you make your data and documentation FAIR?
https://www.go-fair.org/fair-principles/
F: GitHub directory, unique reference directory where the Data was retreived. 
A: GitHub account needed. Only published directories can be seen. 
I: use the same names and identifiers as intended in the raw dataset. 
R: Document metadata clearly. Generate Code that is reusable (eg. relative paths)


## How do you ensure compliance with CARE principles / equitable access and benefit-sharing?
https://www.gida-global.org/care
