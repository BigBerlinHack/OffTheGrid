### oxygen (of 15 candidates)
> Hallo, ich bins Renate. Mein Mann hat einen Sauerstoffkonzentrator im Schlafzimmer stehen, das Ding läuft noch mit der Restbatterie, aber maximal noch zwei Stunden. Wir wohnen im 2. OG, Lindenplan 8, Wohnung 3. Ich hab Angst dass er dann keine Luft mehr bekommt. Seine Nummer ist mein Handy, 0157 3392 8410. Wir kommen die Treppe nicht gut runter, er ist 71.
```json
{"category": "power_dependent_device", "urgency": "critical", "address": "Lindenplan 8, Wohnung 3, 2. OG", "people_count": 2, "vulnerable_groups": ["elderly"], "needs": ["power for oxygen concentrator", "help leaving the flat"], "contact": "0157 3392 8410", "next_action": "dispatch_now", "follow_up_question": null, "language": "de"}
```

### gas (of 2 candidates)
> Ich ruf hier mal für meine Mutter an, sie ist 78 und sitzt im ersten Stock, aber unten im Haus riecht es stark nach Gas, im Keller steht das Wasser schon. Adresse Birkenwäldchenweg 8, 1. OG. Ihre Nummer ist 0152 44789123.
```json
{"category": "hazard", "urgency": "critical", "address": "Birkenwäldchenweg 8, 1. OG", "people_count": 1, "vulnerable_groups": ["elderly"], "needs": ["evacuation from gas smell", "gas leak check"], "contact": "0152 44789123", "next_action": "dispatch_now", "follow_up_question": null, "language": "de"}
```

### no address (of 27 candidates)
> um yes hello, sorry, I'm calling for my neighbour, she's 82 and bedridden, the lift is out and the whole building system is offline, I can't get her down on my own if we need to evacuate
```json
{"category": "evacuation_help", "urgency": "high", "address": null, "people_count": 1, "vulnerable_groups": ["elderly", "disabled"], "needs": ["help leaving the flat", "stretcher or carry assistance"], "contact": null, "next_action": "ask_followup", "follow_up_question": "What is the building address and floor where she lives?", "language": "en"}
```

### English (of 37 candidates)
> um yes hello sorry, I'm calling because my neighbour, she's about 80, I haven't seen her since yesterday evening and her ground-floor flat is right by the canal, the water's been rising all morning, I knocked but no answer... I'm really worried
```json
{"category": "vulnerable_person", "urgency": "high", "address": null, "people_count": 1, "vulnerable_groups": ["elderly"], "needs": ["welfare check"], "contact": null, "next_action": "ask_followup", "follow_up_question": "What is her address and flat number?", "language": "en"}
```

### information question (of 21 candidates)
> Kurz gefragt: Komme ich nach der Entschärfung heut Abend zurück in meine Wohnung oder bleibt der Bereich länger gesperrt? Wohn in der Tannenheck.
```json
{"category": "information", "urgency": "low", "address": "Tannenheck", "people_count": null, "vulnerable_groups": [], "needs": ["return time after evacuation"], "contact": null, "next_action": "info_only", "follow_up_question": null, "language": "de"}
```

