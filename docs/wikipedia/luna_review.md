# Follow-up review of Luna candidates

These pairs were outside the original 4,462-pair screen. Each number links to the original questions, translations, answers and evidence. The earlier Luna labels are preserved in [combined.csv](combined.csv).

QA and Passage count toward the total. QA means the training question or answer gives a core answer fact. Passage means the retained training excerpt supplies a key detail. Partial covers incomplete or differently scoped facts. Unsupported means the requested fact is absent.

| Luna pair | Evaluation question in English | Decision | Reason |
|---|---|---|---|
| [6](../../matches.md#pair-6) | What is lonafarnib and what are its effects in the treatment of progeria? | Partial | Both mention weight gain. The passages differ in how they describe the effect and the strength of the evidence in humans. |
| [7](../../matches.md#pair-7) | When did Charles Dickens begin publishing his first novel? | Partial | Both mention serialization of The Pickwick Papers. Training gives 1836 and evaluation gives March 31. The training question asks when writing began. |
| [11](../../matches.md#pair-11) | In what year was the Pinocchio animated film made? | Passage | Both passages identify Disney’s animated Pinocchio as a 1940 film. The questions distinguish production and release, so only the shared film year counts. |
| [12](../../matches.md#pair-12) | What is the Mohs scale, and how is it used to determine the hardness of minerals? | Passage | The passage explains how scratch comparisons order minerals by relative hardness. The training answer alone gives only the property measured. |
| [13](../../matches.md#pair-13) | What is the relationship between longitude and time difference? | Passage | The passage states the conversion of one hour per 15 degrees of longitude. |
| [14](../../matches.md#pair-14) | Who published the work "On the Origin of Species" in 1859? | Passage | The passage names Charles Darwin and dates publication of On the Origin of Species to November 24, 1859. |
| [15](../../matches.md#pair-15) | Who was Nefertari? | Passage | Both identify Nefertari as a wife of Ramesses II. The training question asks for her father-in-law. |
| [16](../../matches.md#pair-16) | What is astrochemistry, and which theory about the origin of life does it support? | Partial | Both discuss extraterrestrial molecular precursors. The meteorite study leaves the definition of astrochemistry and the interstellar evidence unspecified. |
| [17](../../matches.md#pair-17) | Who sang the song Thanks for the Memory for the film The Big Broadcast of 1938? | Passage | The passage names both Bob Hope and Shirley Ross as the performers in The Big Broadcast of 1938. |
| [18](../../matches.md#pair-18) | How can Windows programs be run on Linux using Wine? | Unsupported | The training text describes Wine’s purpose. It gives no method for running a Windows program with it. |
| [20](../../matches.md#pair-20) | What is Apple's iCloud service? | QA | The training answer defines iCloud as Apple’s cloud storage service. Evaluation also mentions synchronization. |
| [21](../../matches.md#pair-21) | How was the Gregorian calendar reform carried out? | Passage | Both give the two parts of the reform, the Julian calendar and the church’s lunar cycle. |
| [25](../../matches.md#pair-25) | Why was Concorde retired from service in 2003? | Passage | Both connect retirement to the crash, the aviation downturn and the loss of Airbus maintenance support. |
| [26](../../matches.md#pair-26) | What symptoms are associated with COVID-19? | Partial | The symptom lists share fever, cough and breathing difficulty. Each list also contains distinct symptoms. |
| [28](../../matches.md#pair-28) | When did the space shuttle Atlantis land for the last time? | Passage | The passage dates the end of Atlantis’s final flight to July 21, 2011. The question alone gives only the month. |
| [29](../../matches.md#pair-29) | How many plenary sessions must the European Parliament hold in Strasbourg each year? | Passage | The passage specifies twelve sessions a year in Strasbourg. The training answer names Brussels. |
| [31](../../matches.md#pair-31) | When was Pest united with Buda and Óbuda to form Budapest? | Passage | The full training excerpt explicitly dates the union of Buda, Óbuda and Pest to November 17, 1873. |
| [32](../../matches.md#pair-32) | Which Alestorm music video parodies Lady Gaga’s video for “Telephone”? | Unsupported | Training identifies participants in Telephone but never mentions the Alestorm parody or Magnetic North. |
| [33](../../matches.md#pair-33) | What arguments have been presented for the nonexistence of God? | Partial | The problem of evil is one of four arguments listed in evaluation. Training discusses a response to that argument. |
| [35](../../matches.md#pair-35) | Who discovered the first antibiotic substance, and in what year? | Passage | The passage supplies both Fleming and 1928 for the discovery of penicillin. |
| [37](../../matches.md#pair-37) | What happened in Oslo in July 2011? | Passage | The passage identifies both July 2011 attacks in Oslo and on Utøya. Its two counts sum to 77. The recorded answer of eight covers only Oslo. |
| [38](../../matches.md#pair-38) | How did the introduction of the polio vaccine affect the incidence of polio in the United States? | Passage | Both report a sharp fall in US polio incidence after Salk vaccination. Training gives case counts and evaluation gives rates, so only the trend counts. |
| [39](../../matches.md#pair-39) | What is pH, and what is the pH of pure water? | Partial | Training gives a related definition using hydrogen ion activity but omits the pH of pure water. |
| [41](../../matches.md#pair-41) | What were the four original castes in the Indian social system? | Passage | The passage lists all four groups in the same order. The training answer names only the first. |
| [42](../../matches.md#pair-42) | What are the therapeutic uses of cannabinoids? | Partial | The answer describes pain and seizure relief specifically for cannabidiol. Evaluation asks about cannabinoids as a class. |
| [43](../../matches.md#pair-43) | Who was Thomas Merton? | Passage | The passage identifies Merton as an American Trappist monk, writer, theologian, poet and activist. |
| [44](../../matches.md#pair-44) | Who was Polyphemus in the myth about the Cyclopes? | Passage | Both passages identify Polyphemus as a Cyclops and son of Poseidon. |
| [45](../../matches.md#pair-45) | What did the mapping of Neanderthal DNA in 2006 reveal about hybridization between modern human races and older human types? | Partial | Training estimates shared DNA. It leaves the 2006 study and its stated conclusion about hybridization implicit. |
| [48](../../matches.md#pair-48) | Who is Will Mellor? | Passage | The passage identifies Mellor as the actor who played Gaz in Two Pints of Lager and a Packet of Crisps. |
| [49](../../matches.md#pair-49) | When did Rumi die? | Passage | Rumi’s biographical dates supply the requested death date of December 17, 1273. |
| [51](../../matches.md#pair-51) | What was the band INXS's first name before 1980? | Passage | The passage explicitly gives The Farriss Brothers as the original name of INXS. |
| [53](../../matches.md#pair-53) | Who developed the iZombie series? | QA | The training question names Rob Thomas and Diane Ruggiero-Wright as developers. The evaluation passage describes Thomas taking on the job. |
| [54](../../matches.md#pair-54) | What was "Kristallnacht" in Germany in 1938? | Passage | The passage identifies Kristallnacht as a pogrom against Jews in Nazi Germany on November 9–10, 1938. |
| [56](../../matches.md#pair-56) | What percentage of the population in Denmark belongs to the Lutheran state church? | Unsupported | The passage names the church and its denomination but gives no membership percentage. |
| [58](../../matches.md#pair-58) | What happened during Kristallnacht in November 1938? | Passage | Both describe the November 1938 anti-Jewish pogroms and identify the SA and civilians as perpetrators. |
| [59](../../matches.md#pair-59) | What is "Hillbilly Elegy" by J. D. Vance about? | Passage | Both describe Vance’s memoir as an account of his upbringing and Appalachian culture. |
| [62](../../matches.md#pair-62) | What is the purpose of the hardy hole on an anvil? | Passage | Both define the hardy hole as the square opening that holds specialized forming and cutting tools. |
| [64](../../matches.md#pair-64) | What is process theology and who influenced its development? | Partial | Whitehead is linked to process philosophy. The training text omits the link to process theology and Hartshorne’s role. |
| [65](../../matches.md#pair-65) | What is youtiao commonly eaten with in Laos? | Partial | Congee overlaps, but training lacks the Lao context and omits the usual coffee pairing. |
| [66](../../matches.md#pair-66) | What role does Akvavit play in traditional Norwegian Christmas meals? | QA | The question explicitly places Akvavit alongside pinnekjøtt at Norwegian Christmas meals. Evaluation adds a digestive role. |
| [68](../../matches.md#pair-68) | Who was the first gymnast to score a perfect "ten" at the Olympic Games? | Passage | Both identify Nadia Comăneci as the first gymnast awarded an Olympic perfect ten in Montreal in 1976. The ages differ. |
