# Template Documentation and Data Management Plan
Meredith C. Schuman
Remember, data include metadata!

## Where do I store my files?
- How and where are my files backed up and archived? 

On my local harddrive and online on the GitHub repository (synchronize changes).

- How do you ensure that files are never without a backup?

Good practice to commit changes every once in a while or at least after every working session. Synchronize changes to online GitHub repository. 

- How do you ensure that there are back-ups and an archive over the longer term?

Keep my GitHub login and account active. Make the repository publically available, so that it is always accessible per link. 

- How do you implement version control? https://git-scm.com/book/ms/v2/Getting-Started-About-Version-Control

I worked in the main branch this time, since I was the only developer. However, next time, I should create a working branch, so potentially other developers can collaborate and different versions can be stored. 

## How are my processes documented?
- Where do you document your / the project’s “data story” so that others can understand? This includes motivation and reasoning, scope, research questions, hypotheses, tests, and essential references and input (appropriately credited and cited).

In a word document. However this is not accessible to everyone (licence needed). All the references should be given and also the repository where the data is retreived. The DataStory should be kept short, therfore all additional information should be written down in the README or in the commenting section of the code. 

- Where do you document any required permission to use or share data and other materials?

Since I didn't produce the data myself, I don't have to declare a permission but rather make clear where the data was retreived and who takes credit for it. 

- Where do you document your exact protocols including all required materials and their sources, models, serial numbers, etc.? (Even if you use “the same” protocol, it might be slightly changed in each case to accommodate specific aspects of the samples or dataset, or you might use a different instrument, etc.)

Metadata should be in the same repository as the data itself. 

## How are the integrity and traceability of my data and analyses ensured?
- How do you ensure explicit and reproducible data curation and analysis (ideally using well-documented scripts including environment(s))?

Create a virtual environment that can be used to reproduce the data (uv venv), including installed packages. Comment out every step, so that it is understandable and appliable also with other code if needed. 

- How do you ensure the integrity of your raw data, i.e., that raw data are not modified?

By always making copies of the raw data while modifying /wrangling it. 

- How do you make clear which is the current version, which are the raw data, which stage of processing is which, and so on?

Since I work alone on the project, always the updated version is the newest. This should be improved next time by working in a branch, so that versions can be tracked and reused. Where the raw data is stored and where to find it is declared in the readme, since it is to large to synchronize with the GitHub repository. (I had to use a .gitignore file).  

- When and how do others check your work for mistakes?

Debug function, but not revised by another human. It is important to check if other people understand the workflow, directory and data retreival before publishing. 

- When and how do you check whether someone else can reproduce your work?

This time I worked alone. It would be better next time to ask colleagues to reproduce it. Work in teams and then compare the results > are they the same ? 

## How do you make your data and documentation FAIR?
https://www.go-fair.org/fair-principles/

Findable: GitHub directory, unique reference directory where the Data was retreived.

Accessible: GitHub account needed. Only published directories can be seen. 

Interoperable: use the same names and identifiers as intended in the raw dataset. 

Reproducable: Document metadata clearly. Generate Code that is reusable (eg. relative paths)


## How do you ensure compliance with CARE principles / equitable access and benefit-sharing?
https://www.gida-global.org/care

The data was retreived by Walker et al. Wheter the CARE principles were followed in their research process is mentioned in their metadata. As second user of the data, one is also responsible, that these principles were followed, if I want to use them. 

Collective Benefit: Indigenous people (eg. people who lived where data from tropical plants were collected) should benefit from the data. Money should also go to equitable outcome, development and innovation. 

Authority to Control: rights and interests of indigenous people where data was retreived should be respected and empowered. Data for governance and governance for data. 

Responsibility: Those that have contanct with indigenous people during data collection have responsibility for positive relationsships. Data should be grounded in the worldview (values and principles) of indigenous people. 

Ethics: Indigenous peoples life and wellbeeing should be primary concern in data lifecycle. Justice and future use for indigenous community should be considered. No stigmatization, abuse of culture and knowledge of indiginous people. 

