// Creates the USER TEST form (tasks + SUS) in your own Google account.
// How to use: at script.google.com make a NEW project, paste all of this, save, then press "Run".
// The SUS statements are the standard version (Lewis 2018, Figure 1; item 8 with "awkward").

function createUserTestForm() {
  var form = FormApp.create('WattTrace: User test');
  form.setDescription(
    'Thank you for testing WattTrace! Please fill in this form after the three tasks. ' +
    'It takes about 5 minutes. Your name is not needed.'
  );
  form.setProgressBar(true);
  form.setCollectEmail(false);
  form.setLimitOneResponsePerUser(false);
  form.setConfirmationMessage('Thank you very much for your help!');

  // ---- Part 1: code and background ----
  form.addPageBreakItem().setTitle('Part 1 of 4: About you');

  form.addTextItem()
    .setTitle('Participant code (Alireza gives you this, e.g. P01)')
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('What describes you best?')
    .setChoiceValues(['Student', 'Analyst (energy or climate)', 'Researcher', 'Teacher'])
    .showOtherOption(true)
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('How much do you know about energy and emissions?')
    .setChoiceValues(['Nothing', 'A little', 'Some', 'A lot'])
    .setRequired(true);

  // ---- Part 2: task answers ----
  form.addPageBreakItem()
    .setTitle('Part 2 of 4: Your answers to the tasks')
    .setHelpText('Write the number you found in the tool. If you did not find it, write "no".');

  form.addTextItem()
    .setTitle('Task 1: Emissions of the data centers in Texas (state rate), in Mt CO2e')
    .setRequired(true);

  form.addTextItem()
    .setTitle('Task 2: Virginia, AI share 20%: the AI part, in Mt CO2e')
    .setRequired(true);

  form.addTextItem()
    .setTitle('Task 3: Virginia with 10,000,000 MWh: total emissions, in Mt CO2e')
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Task 3: Could you download the results as a file?')
    .setChoiceValues(['Yes', 'No'])
    .setRequired(true);

  // ---- Part 3: SUS ----
  form.addPageBreakItem()
    .setTitle('Part 3 of 4: How easy was it?')
    .setHelpText('"The system" means WattTrace. Please answer every line. Go with your first feeling.');

  var sus = [
    'I think that I would like to use this system frequently.',
    'I found the system unnecessarily complex.',
    'I thought the system was easy to use.',
    'I think that I would need the support of a technical person to be able to use this system.',
    'I found the various functions in this system were well integrated.',
    'I thought there was too much inconsistency in this system.',
    'I would imagine that most people would learn to use this system very quickly.',
    'I found the system very awkward to use.',
    'I felt very confident using the system.',
    'I needed to learn a lot of things before I could get going with this system.'
  ];

  form.addGridItem()
    .setTitle('How much do you agree?')
    .setRows(sus)
    .setColumns(['1 - Strongly disagree', '2', '3', '4', '5 - Strongly agree'])
    .setRequired(true);

  // ---- Part 4: comments ----
  form.addPageBreakItem().setTitle('Part 4 of 4: Your comments (optional)');

  form.addParagraphTextItem()
    .setTitle('What was difficult or not clear?')
    .setRequired(false);

  form.addParagraphTextItem()
    .setTitle('What should be better?')
    .setRequired(false);

  try { form.setPublished(true); } catch (e) {}
  form.setAcceptingResponses(true);

  Logger.log('LINK FOR THE PARTICIPANTS: ' + form.getPublishedUrl());
  Logger.log('LINK TO EDIT THE FORM AND SEE ANSWERS: ' + form.getEditUrl());
}
