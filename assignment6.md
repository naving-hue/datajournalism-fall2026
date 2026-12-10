# Navin's Assignment 6: Automating charts with Codex and Datawrapper

*NOTE: I have chosen the option to count Assignment #6 as two assignments after responding to an email you sent me*

[Sample D.C. Council Bill Data](https://github.com/shmcminn/au-datajour-fall26/blob/master/class12/bill_categories_sample.csv)


Assignment 6 To Do
Upload these to your assignment repository:

assignment6.py: Your final working Python script. It should request the API key at runtime.
assignment6.md: Include links to all three published Datawrapper charts; your flow chart (can be an image or markdown); your three independent count checks from section 4.

- use codex to build a repeatable Python script (.py file)
- the file should use the sample D.C. Council bill data to programmatically Datawrapper charts
    - Chart 1: housing
    - Chart 2: education
    - Chart 3: business
- charts should show the number of bills in that category @ each legislative status
- direct codex through prompts
- explain what the coding script does, check results, and make good chart design choices


Treat your API key like a password. Do not paste it into a Codex conversation or include it in your Python code. Ask Codex to make the script request the key through a terminal input prompt when it runs, with the characters visible as you enter them. Paste the key at that prompt and press Enter. The script should use the key without saving it in a file.

2. Sketch the process before asking Codex to build it
Draw a first version of a flowchart showing how you think the tool should work. Pen and paper may be easiest, or you can write it in markdown. Use it to organize your prompts. After the script works, revise the drawing to show what it actually does; submit that final version.

You can use this as an example of a data pipeline flow chart: Example from class

The flowchart needs to explain more than “data → API → charts.” At minimum, show:
- The input file and what information it includes.
- How it decides which bills belong in each chart.
- How individual bill records become counts by status.
- Which steps repeat for housing, education and business. Indicate that these are repeating sections, rather than drawing three unrelated workflows.
- What data and design settings get sent to Datawrapper, and where the API key is used.


3. Build the script through Codex prompts
Prompt Codex to generate a Python script (py file) that takes the sample data and makes 3 charts (1 for housing, 1 for education, 1 for business) via the Datawrapper API. The charts should show the number of bills by status, like our in-class example.

Run the finished script yourself in the Terminal app.

I should be able to put your script and the supplied CSV in the same folder, run uv run assignment6.py from that folder in the terminal, and enter my own API key at the prompt. If this does not work, you will not receive full points for this assignment.

Chart requirements
Use a consistent status order across the three charts:
- New
- Under Council Review
- Enacted
- Under Congressional Review
- Official Law

Do not show withdrawn bills. Include statuses with zero bills so readers can compare the charts consistently.

You must use Codex to change the script and apply your design changes through the API. This is so the submitted script reproduces the design of the charts you submit. Changes made only by clicking in the Datawrapper editor will not accomplish that.

Each chart must have:
- An appropriate chart type and readable labels.
- A clear headline and a description of what is being counted.
- Your name in the byline and a source credit to D.C. Council.=
- A note explaining that the categories can overlap.
- Write your own headlines, descriptions and notes, then ask Codex to apply them via the Python script.

Your script can create new charts each time you run it or update the existing charts. Tell Codex which you want when creating the Python script.

Once you're happy with your charts, ask Codex to publish your charts so the links can be viewed without signing into your account. Keep the published versions consistent with your final script -- you should not be making changes to the charts in the web browser.

4. Check the chart counts
Use Excel or another independent method to verify one status count in each category against the supplied CSV: one housing count, one education count and one business count. In your Markdown submission, identify the category and status you checked, explain how you checked it (ie pivot tables, filtering, etc.) and report both your independent count and the chart's count. (If you identify any errors through this check, fix them before submitting the assignment.)

What to turn in
Upload these to your assignment repository:
- assignment6.py: Your final working Python script. It should request the API key at runtime.
- assignment6.md: Include links to all three published Datawrapper charts; your flow chart (can be an image or markdown); your three independent count checks from section 4.

AI use
My disclosure: I used OpenAI's Codex to write and edit portions of this assignment.

The following should represent your own writing and thought process: 
- Do not use AI to write your headlines, descriptions, notes or other chart text; create your flowchart; or write your explanations of the independent count checks.
- For the chart text you write, you should provide it to Codex and ask it to apply that text to the Datawrapper charts via the Python script.

How this will be graded
I will attempt to run your script with my API key; look at the charts it creates to see if they match yours; and check if the data in the charts is accurate. I will grade via the following rubric:

Script: Reads the supplied data, calculates the correct counts and creates all three charts through the API with the submitted design. Runs with uv run assignment6.py from the folder containing the script and supplied CSV, and requests the API key as directed.
Chart design, labeling and accuracy: Readable charts with appropriate headlines, descriptions, sources, notes and consistent comparisons. Your markdown file includes three independent count checks with correct results and a clear explanation of the checking method.
Flowchart and reasoning: Accurately explains the input, category selection, counting, repetition, data and design settings sent to Datawrapper, and use of the API key, with clear evidence that you understand the process
