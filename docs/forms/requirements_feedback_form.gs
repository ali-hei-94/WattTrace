// Creates the feedback form in your own Google account.
// How to use: paste all of this at script.google.com, save, then press "Run".

function createFeedbackForm() {
  var form = FormApp.create('WattTrace: What should the tool do?');
  form.setDescription(
    'Hi! For my master seminar I am building a free tool called WattTrace. It estimates the greenhouse gas ' +
    'emissions from the electricity that data centers use in Virginia, Texas and California, ' +
    'and how much of this may come from AI.\n\n' +
    'Please tell me what is important for you. It takes about 5 minutes. ' +
    'There are no right or wrong answers. Your name is not needed.\n\n' +
    'Thank you! Alireza Heidary'
  );
  form.setProgressBar(true);
  form.setCollectEmail(false);
  form.setLimitOneResponsePerUser(false);
  form.setConfirmationMessage('Thank you very much for your help!');

  // ---- Part A: About you ----
  form.addPageBreakItem().setTitle('Part 1 of 3: About you');

  form.addMultipleChoiceItem()
    .setTitle('What describes you best?')
    .setChoiceValues(['Student', 'Analyst (energy or climate)', 'Researcher', 'Teacher'])
    .showOtherOption(true)
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('How much do you know about energy and emissions?')
    .setChoiceValues(['Nothing', 'A little', 'Some', 'A lot'])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Have you used a tool like this before?')
    .setChoiceValues(['No', 'Yes'])
    .setRequired(false);

  // ---- Part B: What the tool should do ----
  form.addPageBreakItem()
    .setTitle('Part 2 of 3: What the tool should do')
    .setHelpText('Must have = the tool is not useful without it. Nice to have = good, but not needed. Not needed = I would not use it.');

  var items = [
    '1. Choose a state and see the emissions of its data centers',
    '2. Type your own electricity number (newer or local data)',
    '3. Change the share of AI and see the new result',
    '4. See three AI cases together: low 10%, medium 15%, high 20%',
    '5. See the result with a second, more local emission rate',
    '6. Compare the result with other studies and see why they differ',
    '7. See where every number comes from (data source)',
    '8. Download the results as a file (opens in Excel)',
    '9. Install and start the tool alone in less than 15 minutes',
    '10. Automatic tests that show the results are correct',
    '11. Add a new state or year only by adding data (no code change)',
    '12. See several states in one table or chart',
    '13. A clear note that all numbers are estimates and the AI share is an assumption'
  ];

  form.addGridItem()
    .setTitle('The tool lets you ...')
    .setRows(items)
    .setColumns(['Must have', 'Nice to have', 'Not needed'])
    .setRequired(true);

  var top3 = form.addCheckboxItem()
    .setTitle('Which items are the MOST important for you? (choose up to 3)')
    .setChoiceValues(items)
    .setRequired(false);
  top3.setValidation(FormApp.createCheckboxValidation().requireSelectAtMost(3).build());

  form.addCheckboxItem()
    .setTitle('These ideas are NOT planned for the first version. Should one of them be in it? (choose any)')
    .setChoiceValues([
      'Emissions with the company\'s green energy contracts (market-based method)',
      'Emissions for every hour of the day',
      'Water use of data centers',
      'Crypto-mining',
      'None, later is OK'
    ])
    .setRequired(false);

  // ---- Part C: Your ideas ----
  form.addPageBreakItem()
    .setTitle('Part 3 of 3: Your ideas (optional)')
    .setHelpText('Short answers are fine. You can also skip these questions.');

  form.addParagraphTextItem()
    .setTitle('Is something missing? What else should the tool do?')
    .setRequired(false);

  form.addParagraphTextItem()
    .setTitle('Was any item not clear? Which one?')
    .setRequired(false);

  form.addMultipleChoiceItem()
    .setTitle('Would you use a tool like this?')
    .setChoiceValues(['Yes', 'Maybe', 'No'])
    .setRequired(false);

  form.addParagraphTextItem()
    .setTitle('Why or why not?')
    .setRequired(false);

  // Make sure the form is open for answers.
  try { form.setPublished(true); } catch (e) {}
  form.setAcceptingResponses(true);

  Logger.log('LINK TO SEND TO PEOPLE: ' + form.getPublishedUrl());
  Logger.log('LINK TO EDIT THE FORM AND SEE ANSWERS: ' + form.getEditUrl());
}
