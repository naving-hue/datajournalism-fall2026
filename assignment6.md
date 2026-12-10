# Navin's Assignment 6: Automating charts with Codex and Datawrapper

*NOTE: I have chosen the option to count Assignment #6 as two assignments after responding to an email you sent me*

[Sample D.C. Council Bill Data](https://github.com/shmcminn/au-datajour-fall26/blob/master/class12/bill_categories_sample.csv)

## Part 1 - Read the Guide + Set Up Datawrapper API

This is my API Key: z9UAky1fobSRV6fncYWaOequ9Hop7VyejdrngbkeoIRL2LE2oYOU98yAsa9jVYpO 

I did not share this key with Codex or in the python code that it wrote. This is the first time I am pasting it other than when I used it in my terminal to allow Codex to make the edits I wanted on my drafted charts.

## Part 2 - Sketch the process before asking Codex to build it

[Navin’s Flowchart Assignment 6.pdf](https://github.com/user-attachments/files/36136129/Navin.s.Flowchart.Assignment.6.pdf)

In the above flowchart, I describe the process, post revision, that I took to complete the assignment. Initially, you must make sure Codex installs uv for you along with providing it with access to both uv & the Mac Terminal. Along with this you ask Codex to install Python 3.12 so it can write the code.

After preparing your Codex, you must give it "context" to work with for the assignment. This, for me, included the link to the Palewire article on Datawrapper & Python. Along with this I specified that Codex should NOT download Jupyter or create an ".ipynb file" as per the instructions. I also created a Datawrapper account and made an API, so that Codex could utilize the Datawrapper resource to create code that would automate the making of a publishable chart. With this info given, Codex will create the Python code that, when run in the terminal, will take me to the first drafts of each of the 3 charts. 

After this, I made sure that the code actually worked and I asked Codex for a command I could enter in my Terminal that would eventually spit out the 3 links to the charts. After receiving the code, I pasted it into my Terminal and hit enter. This, then, would access the files on my local machine, using the written Python, and would use Datawrapper to create the 3 charts. After creating the charts, Codex's code would grab the links and paste them on my Terminal after I entered the API Key.

After confirming that this worked, I went through a revision process where I would ask Codex to make changes to the charts, it would edit the code and then output another prompt I could put in my Terminal. Then I would follow the same steps of entering my API Key, copying the given links and reviewing the 3 charts. After adding headlines, descriptions, credits and notes to the charts, I was satisfied with the results. I then asked Codex to publish the 3 charts and then accessed the links through the same method as before. This time though, the links were completed charts available online.

After all of this, I did the fact-checking portion of the assignment by opening the CSV file in Excel. There, I chose a method, which I detail near the bottom of this page, of checking if the chart data was correct and I found that it was.

## Part 3 - Build the script through Codex prompts

The python code that Codex wrote for this is in the assignment6.py which is uploaded in my assignment repository.

The links to each chart are below:

[Housing Chart](https://datawrapper.dwcdn.net/uNnRn/1/) 

[Education Chart](https://datawrapper.dwcdn.net/fn00j/1/) 

[Business Chart](https://datawrapper.dwcdn.net/NHOqj/1/) 


Prompt Codex to generate a Python script (py file) that takes the sample data and makes 3 charts (1 for housing, 1 for education, 1 for business) via the Datawrapper API. The charts should show the number of bills by status, like our in-class example.
I should be able to put your script and the supplied CSV in the same folder, run uv run assignment6.py from that folder in the terminal, and enter my own API key at the prompt. If this does not work, you will not receive full points for this assignment.

## Part 4 - Check the chart counts

Here is the link to the excel sheet that has my counts: [Chart Counts](https://american0-my.sharepoint.com/:x:/g/personal/ng3757a_american_edu/IQBIBlYKUHp3So13BK7MdWPaAbEwTqB0wjJsg3QNKrMaxuE?e=ZsNvdm)

For the chart count checking, I decided to open the Sample D.C. Council Bill Data in Excel. From there I was shown 5 columns: Legislation, Status, Housing, Education and Business. The method I chose to confirm that the chart number counts matched the data in the file used Copy, Paste, Cut, Pivot Tables (Sums & Rows). 

Before creating the Pivot Tables, I ran into the issue of selecting columns that were not adjacent to each other. I knew there was most likely a more-efficient way of selecting data without the condition that the data was next to other data, but I couldn't figure it out. To get around this though, I copied or cut each of the three categories (housing, education & business) and made a duplicate adjacent to it. Then I added another Status column. I made three different tabs, one for each Pivot Table, and set the Status column as the "Row" tab, the first category column above Status under the "Row" tab, and then the second category column under the "Sum" tab. Placing the Status under "Row" would make it so that the 6 options for Status (Enacted, New, Official Law, Under Congressional Review, Under Council Review & Withdrawn) would make up each row. Placing the first category column under "Row" would differentiate the data by TRUE and FALSE values. The second category column (the copy) being under "Sum" made it so that the actual count of that category's values was apparent. Then, I just needed to count up the TRUE values and disregard the FALSE values.

The following results were confirmed between the file data and the charts Codex created:

__Housing__
- Enacted - Number of Cases: 2
- Official Law - Number of Cases: 20
- Under Council Review - Number of Cases: 68

*Under Congressional Review & New are excluded from Housing due to having no values on the spreadsheet = 0 Cases*

__Education__
- Enacted - Number of Cases: 2
- Official Law - Number of Cases: 17
- Under Council Review - Number of Cases: 40

*New & Under Congressional Review are excluded from Education due to having no values on the spreadsheet = 0 Cases*

__Business__
- Enacted - Number of Cases: 1
- Official Law - Number of Cases: 29
- Under Congressional Review - Number of Cases: 3
- Under Council Review - Number of Cases: 90

*New is excluded from Business due to having no values on the spreadsheet = 0 Cases*

__*Withdrawn is excluded from Housing, Education & Business due to the assignment guidelines stating to not include Withdrawn Cases in the chart.*__

All results above match the results that I have on each Chart meaning that the data was accurately transferred.

## AI use
My disclosure: I used OpenAI's Codex to write and edit portions of this assignment.

What to turn in
Upload these to your assignment repository:
- assignment6.py: Your final working Python script. It should request the API key at runtime.
- assignment6.md: Include links to all three published Datawrapper charts; your flow chart (can be an image or markdown); your three independent count checks from section 4.



