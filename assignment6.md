<img width="169" height="97" alt="image" src="https://github.com/user-attachments/assets/4abb25c1-1779-4c5d-b807-81f8fb298665" /># Navin's Assignment 6: Automating charts with Codex and Datawrapper

*NOTE: I have chosen the option to count Assignment #6 as two assignments after responding to an email you sent me*

[Sample D.C. Council Bill Data](https://github.com/shmcminn/au-datajour-fall26/blob/master/class12/bill_categories_sample.csv)

What to turn in
Upload these to your assignment repository:
- assignment6.py: Your final working Python script. It should request the API key at runtime.
- assignment6.md: Include links to all three published Datawrapper charts; your flow chart (can be an image or markdown); your three independent count checks from section 4.

## Part 1 - Read the Guide + Set Up Datawrapper API

This is my API Key: z9UAky1fobSRV6fncYWaOequ9Hop7VyejdrngbkeoIRL2LE2oYOU98yAsa9jVYpO 

I did not share this key with Codex or in the python code that it wrote. This is the first time I am pasting it other than when I used it in the terminal to allow Codex to make the edits I wanted on my drafted charts.

To write
- explain what the coding script does, check results, and make good chart design choices

2. Sketch the process before asking Codex to build it
to sketch:
- Draw a first version of a flowchart showing how you think the tool should work.
- Pen and paper may be easiest, or you can write it in markdown. Use it to organize your prompts.
- After the script works, revise the drawing to show what it actually does; submit that final version.

The flowchart needs to explain more than “data → API → charts.” At minimum, show:
- The input file and what information it includes.
- How it decides which bills belong in each chart.
- How individual bill records become counts by status.
- Which steps repeat for housing, education and business. Indicate that these are repeating sections, rather than drawing three unrelated workflows.
- What data and design settings get sent to Datawrapper, and where the API key is used.


3. Build the script through Codex prompts
Prompt Codex to generate a Python script (py file) that takes the sample data and makes 3 charts (1 for housing, 1 for education, 1 for business) via the Datawrapper API. The charts should show the number of bills by status, like our in-class example.

I should be able to put your script and the supplied CSV in the same folder, run uv run assignment6.py from that folder in the terminal, and enter my own API key at the prompt. If this does not work, you will not receive full points for this assignment.

Chart requirements
Use a consistent status order across the three charts:
- New
- Under Council Review
- Enacted
- Under Congressional Review
- Official Law

Each chart must have:
- An appropriate chart type and readable labels.
- A clear headline and a description of what is being counted.
- Your name in the byline and a source credit to D.C. Council.=
- A note explaining that the categories can overlap.
- Write your own headlines, descriptions and notes, then ask Codex to apply them via the Python script.

Your script can create new charts each time you run it or update the existing charts. Tell Codex which you want when creating the Python script.

Once you're happy with your charts, ask Codex to publish your charts so the links can be viewed without signing into your account. Keep the published versions consistent with your final script -- you should not be making changes to the charts in the web browser.

## Part 4 Check the chart counts

For the chart count checking, I decided to open the Sample D.C. Council Bill Data in Excel. From there I was shown 5 columns: Legislation, Status, Housing, Education and Business. The method I chose to confirm that the chart number counts matched the data in the file used Copy, Paste, Cut, Pivot Tables (Sums & Rows). 

Before creating the Pivot Tables, I ran into the issue of selecting columns that were not adjacent to each other. I knew there was most likely a more-efficient way of selecting data without the condition that the data was next to other data, but I couldn't figure it out. To get around this though, I copied or cut each of the three categories (housing, education & business) and made a duplicate adjacent to it. Then I added another Status column. I made three different tabs, one for each Pivot Table, and set the Status column as the "Row" tab, the first category column above Status under the "Row" tab, and then the second category column under the "Sum" tab. Placing the Status under "Row" would make it so that the 6 options for Status (Enacted, New, Official Law, Under Congressional Review, Under Council Review & Withdrawn) would make up each row. Placing the first category column under "Row" would differentiate the data by TRUE and FALSE values. The second category column (the copy) being under "Sum" made it so that the actual count of that category's values was apparent. Then, I just needed to count up the TRUE values and disregard the FALSE values.

The following results were confirmed between the file data and the charts Codex created:

Housing
- Enacted - Number of Cases: 2
- Official Law - Number of Cases: 20
- Under Council Review - Number of Cases: 68

*Under Congressional Review & New are excluded from Housing due to having no values on the spreadsheet = 0 Cases*

Education
- Enacted - Number of Cases: 2
- Official Law - Number of Cases: 17
- Under Council Review - Number of Cases: 40

*New & Under Congressional Review are excluded from Education due to having no values on the spreadsheet = 0 Cases*

Business
- Enacted - Number of Cases: 1
- Official Law - Number of Cases: 29
- Under Congressional Review - Number of Cases: 3
- Under Council Review - Number of Cases: 90

*New is excluded from Business due to having no values on the spreadsheet = 0 Cases*

__*Withdrawn is excluded from Housing, Education & Business due to the assignment guidelines stating to not include Withdrawn Cases in the chart.*__

All results above match the results that I have on each Chart meaning that the data was accurately transferred.

## AI use
My disclosure: I used OpenAI's Codex to write and edit portions of this assignment.
