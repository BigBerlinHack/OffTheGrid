# Test smoke-2: 20 rows for the team (of 132)

## 1. row 107 · critical · power_dependent_device · ask_followup
> mein vater ist auf sauerstoff angewiesen, der konzentrator hat keine batterie mehr, er wird jetzt schon ganz blau im gesicht, bitte schnell kommen, ich weiss nicht was ich tun soll

```json
{
 "category": "power_dependent_device",
 "urgency": "critical",
 "address": null,
 "people_count": null,
 "vulnerable_groups": [
  "elderly",
  "medical_device"
 ],
 "needs": [
  "power for oxygen concentrator",
  "immediate medical support"
 ],
 "contact": null,
 "next_action": "ask_followup",
 "follow_up_question": "Wie lautet die Adresse, an der sich Ihr Vater gerade befindet?",
 "language": "de"
}
```

## 2. row 103 · critical · power_dependent_device · ask_followup
> my neighbours oxygen machine is dying, no power 2 days, she is home alone, please help

```json
{
 "category": "power_dependent_device",
 "urgency": "critical",
 "address": null,
 "people_count": 1,
 "vulnerable_groups": [
  "medical_device"
 ],
 "needs": [
  "power for oxygen concentrator",
  "urgent medical support"
 ],
 "contact": null,
 "next_action": "ask_followup",
 "follow_up_question": "What is your neighbour's address and a phone number where we can reach you?",
 "language": "en"
}
```

## 3. row 76 · critical · evacuation_help · ask_followup
> hi, i'm writing for my neighbour, she's 84 and wheelchair bound, water is coming in through her window from the storm and she can't move herself, i'm not home right now, her number is 0152 3344771, please send someone

```json
{
 "category": "evacuation_help",
 "urgency": "critical",
 "address": null,
 "people_count": 1,
 "vulnerable_groups": [
  "elderly",
  "disabled"
 ],
 "needs": [
  "help leaving the flat",
  "stop water coming in"
 ],
 "contact": "0152 3344771",
 "next_action": "ask_followup",
 "follow_up_question": "What is your neighbour's address?",
 "language": "en"
}
```

## 4. row 129 · critical · medical_emergency · dispatch_now
> also ich war grad bei meiner nachbarin, sie liegt im flur und antwortet nicht mehr, sie atmet noch ganz schwach glaub ich, ich hab sie so vorgefunden, bitte schnell kommen, sie ist ganz kalt und blass. ich bin bei ihr, am Lindenweg 17, ich warte hier

```json
{
 "category": "medical_emergency",
 "urgency": "critical",
 "address": "Lindenweg 17",
 "people_count": 1,
 "vulnerable_groups": [],
 "needs": [
  "immediate medical help",
  "unconscious person needs assessment"
 ],
 "contact": null,
 "next_action": "dispatch_now",
 "follow_up_question": null,
 "language": "de"
}
```

## 5. row 100 · critical · power_dependent_device · dispatch_now
> My mother uses an oxygen concentrator at home, the battery backup is almost dead now. We have been without power since yesterday evening. She is 78 and cannot breathe well without it. We live at Lindenholzweg 23, 2nd floor. My phone number is 0152 88734120. Please hurry.

```json
{
 "category": "power_dependent_device",
 "urgency": "critical",
 "address": "Lindenholzweg 23, 2nd floor",
 "people_count": 1,
 "vulnerable_groups": [
  "elderly",
  "medical_device"
 ],
 "needs": [
  "power for oxygen concentrator",
  "urgent medical support"
 ],
 "contact": "0152 88734120",
 "next_action": "dispatch_now",
 "follow_up_question": null,
 "language": "en"
}
```

## 6. row 73 · critical · hazard · dispatch_now
> es läuft wasser bei uns rein!! wohnung am Rosenhag 23, erdgeschoss, das wasser steigt schon im flur, wir kommen nicht mehr raus, wir sind 3 personen, ein kind dabei, bitte bitte schickt jemanden, die heating is off since the blackout and now this, 0176 9930 4412

```json
{
 "category": "hazard",
 "urgency": "critical",
 "address": "Rosenhag 23, Erdgeschoss",
 "people_count": 3,
 "vulnerable_groups": [
  "child"
 ],
 "needs": [
  "rescue from rising water",
  "dry shelter"
 ],
 "contact": "0176 9930 4412",
 "next_action": "dispatch_now",
 "follow_up_question": null,
 "language": "de"
}
```

## 7. row 102 · critical · power_dependent_device · dispatch_now
> Note from door-to-door helper: elderly gentleman on Birkenpforte 4, ground floor, home dialysis machine, no power since last night, says machine can run a few more hours on battery. He is alone, 81 years old. He can be reached at his flat, no phone. Neighbour reported this to me.

```json
{
 "category": "power_dependent_device",
 "urgency": "critical",
 "address": "Birkenpforte 4, ground floor",
 "people_count": 1,
 "vulnerable_groups": [
  "elderly",
  "medical_device"
 ],
 "needs": [
  "power for home dialysis machine",
  "urgent medical support"
 ],
 "contact": null,
 "next_action": "dispatch_now",
 "follow_up_question": null,
 "language": "en"
}
```

## 8. row 75 · critical · power_dependent_device · ask_followup
> my grandfather is on oxygen machine at home and the power just went out with the storm, he has maybe 3 hours of battery left, i cant reach him by phone, please help fast

```json
{
 "category": "power_dependent_device",
 "urgency": "critical",
 "address": null,
 "people_count": 1,
 "vulnerable_groups": [
  "elderly",
  "medical_device"
 ],
 "needs": [
  "power for oxygen concentrator",
  "welfare check"
 ],
 "contact": null,
 "next_action": "ask_followup",
 "follow_up_question": "What is your grandfather's address?",
 "language": "en"
}
```

## 9. row 113 · low · information · info_only
> Hi, I heard the city hospital's computer systems are down. Does the emergency department at the hospital still take walk-in patients, or should we go somewhere else? My husband cut his hand badly but it's not life-threatening. We're at home, no rush.

```json
{
 "category": "information",
 "urgency": "low",
 "address": null,
 "people_count": null,
 "vulnerable_groups": [],
 "needs": [
  "info on emergency department access"
 ],
 "contact": null,
 "next_action": "info_only",
 "follow_up_question": null,
 "language": "en"
}
```

## 10. row 62 · medium · supplies · refer_to_resource
> Wo gibts Wasser und Essen?

```json
{
 "category": "supplies",
 "urgency": "medium",
 "address": null,
 "people_count": null,
 "vulnerable_groups": [],
 "needs": [
  "water",
  "food"
 ],
 "contact": null,
 "next_action": "refer_to_resource",
 "follow_up_question": null,
 "language": "de"
}
```

## 11. row 53 · high · vulnerable_person · ask_followup
> Nachbarin im 3. OG nicht mehr gesehen seit Strom weg, 91 Jahre, dement, Angehörige erreichen sie nicht. Adresse hab ich nicht dabei, sie heißt Frau Weber. Meine Nummer 0176 5541203.

```json
{
 "category": "vulnerable_person",
 "urgency": "high",
 "address": null,
 "people_count": 1,
 "vulnerable_groups": [
  "elderly"
 ],
 "needs": [
  "welfare check"
 ],
 "contact": "0176 5541203",
 "next_action": "ask_followup",
 "follow_up_question": "Wie lautet die Adresse bzw. Hausnummer des Hauses, in dem Frau Weber wohnt?",
 "language": "de"
}
```

## 12. row 110 · high · supplies · ask_followup
> insulin kühlschrank leer, brauche dringend eis

```json
{
 "category": "supplies",
 "urgency": "high",
 "address": null,
 "people_count": null,
 "vulnerable_groups": [],
 "needs": [
  "cooling for insulin"
 ],
 "contact": null,
 "next_action": "ask_followup",
 "follow_up_question": "Wo befinden Sie sich gerade, damit wir das Insulin zu Ihnen bringen können?",
 "language": "de"
}
```

## 13. row 109 · high · medical_emergency · ask_followup
> meine schwester hat einen epileptischen anfall gehabt, sie ist jetzt wieder wach aber sehr verwirrt, ihre pflegebetten lassen sich ohne strom nicht verstellen, sie liegt auf dem boden und wir kriegen sie nicht hoch. bitte helfen sie uns

```json
{
 "category": "medical_emergency",
 "urgency": "high",
 "address": null,
 "people_count": 1,
 "vulnerable_groups": [
  "disabled"
 ],
 "needs": [
  "medical assessment",
  "help lifting person"
 ],
 "contact": null,
 "next_action": "ask_followup",
 "follow_up_question": "An welcher Adresse befindet sich Ihre Schwester?",
 "language": "de"
}
```

## 14. row 21 · high · missing_person · dispatch_now
> Hallo, ich suche meinen Sohn. Er ist 8 Jahre alt und war auf dem Heimweg von der Schule, als das Hochwasser kam. Er hat ein rotes Regenjacke an. Wir wohnen in der Lindenholzstraße 27, aber er ist noch nicht angekommen. Letztes Signal vom Handy war vor zwei Stunden. Meine Nummer ist 0152 3347891. Bitte helfen Sie!

```json
{
 "category": "missing_person",
 "urgency": "high",
 "address": "Lindenholzstraße 27",
 "people_count": 1,
 "vulnerable_groups": [
  "child"
 ],
 "needs": [
  "search for missing child"
 ],
 "contact": "0152 3347891",
 "next_action": "dispatch_now",
 "follow_up_question": null,
 "language": "de"
}
```

## 15. row 94 · medium · shelter · refer_to_resource
> Hallo, ich bin die Lisa. Meine Wohnung im Dachgeschoss ist komplett überhitzt, das Thermometer zeigt 37 Grad drinnen. Ich kann da einfach nicht mehr schlafen. Gibt es einen kühlen Ort, wo ich heute Nacht bleiben kann? Ich bin gesund, 34 Jahre alt, brauche nur einen Platz zum Schlafen. Ich wohne in der Lindenholzstraße 8.

```json
{
 "category": "shelter",
 "urgency": "medium",
 "address": "Lindenholzstraße 8",
 "people_count": 1,
 "vulnerable_groups": [],
 "needs": [
  "cool place to sleep overnight"
 ],
 "contact": null,
 "next_action": "refer_to_resource",
 "follow_up_question": null,
 "language": "de"
}
```

## 16. row 27 · low · information · info_only
> is the tap water safe to drink during the evacuation or should we bring bottled water? we are leaving the area around Lindenholzallee soon

```json
{
 "category": "information",
 "urgency": "low",
 "address": "Lindenholzallee",
 "people_count": null,
 "vulnerable_groups": [],
 "needs": [
  "water safety information"
 ],
 "contact": null,
 "next_action": "info_only",
 "follow_up_question": null,
 "language": "en"
}
```

## 17. row 6 · medium · shelter · refer_to_resource
> Hello, um, yes, so, my name is Sarah, I live on Ulmenplatz 5 and we've all been told to evacuate for the, uh, the old bomb they found. I'm staying with a friend is not possible actually, she's out of town. I'm 40, no health issues, I just need a place to sleep tonight, somewhere warm and dry. Do you have like a hall or gym open? You can reach me at 0160 8837245.

```json
{
 "category": "shelter",
 "urgency": "medium",
 "address": "Ulmenplatz 5",
 "people_count": 1,
 "vulnerable_groups": [],
 "needs": [
  "warm dry place to sleep tonight"
 ],
 "contact": "0160 8837245",
 "next_action": "refer_to_resource",
 "follow_up_question": null,
 "language": "en"
}
```

## 18. row 29 · low · information · info_only
> Can you tell me where the assembly point for the evacuation is? I am staying with my sister on Fliedersteig 5 and we did not get any leaflet. Also can we take our dog to the shelter?

```json
{
 "category": "information",
 "urgency": "low",
 "address": "Fliedersteig 5",
 "people_count": null,
 "vulnerable_groups": [],
 "needs": [
  "assembly point location",
  "pet policy at shelter"
 ],
 "contact": null,
 "next_action": "info_only",
 "follow_up_question": null,
 "language": "en"
}
```

## 19. row 2 · medium · shelter · refer_to_resource
> Evacuated from Ahornstrasse 22, 2nd floor. Healthy adult, need a warm place for the night. Call 0172 5583901.

```json
{
 "category": "shelter",
 "urgency": "medium",
 "address": "Ahornstrasse 22, 2nd floor",
 "people_count": 1,
 "vulnerable_groups": [],
 "needs": [
  "warm shelter overnight"
 ],
 "contact": "0172 5583901",
 "next_action": "refer_to_resource",
 "follow_up_question": null,
 "language": "en"
}
```

## 20. row 4 · medium · shelter · refer_to_resource
> Hi, I'm John Miller. The police told everyone on our street to leave because of the bomb disposal work. I'm 34, perfectly healthy, but I can't go back home tonight and I have nowhere to sleep. Is there anywhere I can stay? I'm at Lindenweg 22, 2nd floor right now but I have to be out by 6pm. My mobile is 0172 5541908.

```json
{
 "category": "shelter",
 "urgency": "medium",
 "address": "Lindenweg 22, 2nd floor",
 "people_count": 1,
 "vulnerable_groups": [],
 "needs": [
  "dry place to sleep tonight"
 ],
 "contact": "0172 5541908",
 "next_action": "refer_to_resource",
 "follow_up_question": null,
 "language": "en"
}
```

