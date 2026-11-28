# Test smoke-1: 20 rows for the team (of 152). Messages under 12 words: 12

## 1. row 84 · critical · medical_emergency · dispatch_now
> I'm a neighbour from the flat below. The gentleman in 4B, Sonnenallee 87, has chest pain and shortness of breath since this morning. He's 74 and alone, his phone battery is dead from the outage. I'm with him now, my number is 0176 9987 3312.

```
address: Sonnenallee 87, 4B | people: 1 | groups: ['elderly'] | contact: 0176 9987 3312
needs: ['urgent medical help for chest pain'] | follow_up: None | lang: en
```

## 2. row 33 · critical · medical_emergency · dispatch_now
> Man unconscious outside, storm damage, Ulmenplatz 4

```
address: Ulmenplatz 4 | people: 1 | groups: [] | contact: None
needs: ['urgent medical help', 'unconscious person'] | follow_up: None | lang: en
```

## 3. row 114 · critical · power_dependent_device · dispatch_now
> My mother uses an oxygen concentrator at home and the battery backup is almost dead. We have been without power since last night. She is 78 and gets breathless quickly. Address: Lindenweg 22, 2nd floor. My number is 0157 8845231. Please hurry, I don't know what to do when it stops.

```
address: Lindenweg 22, 2nd floor | people: 1 | groups: ['elderly', 'medical_device'] | contact: 0157 8845231
needs: ['power for oxygen concentrator', 'backup oxygen supply'] | follow_up: None | lang: en
```

## 4. row 151 · critical · power_dependent_device · ask_followup
> Also äh mein Vater, der hat so ein Beatmungsgerät, und der Strom ist ausgefallen wegen dem Hochwasser, äh die Batterie hält noch bis heute Abend glaub ich. Wir sind in der Schulstraße, bei Nummer... ich weiß gerade nicht, ich bin ganz aufgeregt. Wir sind zwei Personen, ich und mein Vater. Er ist 78. Meine Handynummer ist 0151 2345678.

```
address: Schulstraße | people: 2 | groups: ['elderly', 'medical_device'] | contact: 0151 2345678
needs: ['power for ventilator'] | follow_up: Wie lautet die Hausnummer in der Schulstraße? | lang: de
```

## 5. row 9 · critical · evacuation_help · ask_followup
> i cant get out, wheelchair, water rising in my street, please help, phone battery 5%

```
address: None | people: 1 | groups: ['disabled'] | contact: None
needs: ['evacuation by boat or vehicle', 'charging'] | follow_up: What street and house number are you at? | lang: en
```

## 6. row 10 · critical · hazard · ask_followup
> There is a strong smell of gas in the staircase of a building on Lindenstraße, the basement is completely flooded and the smell is getting stronger. I don't live there, I just walked past and heard neighbours talking about it. No one seems to have called anyone yet.

```
address: Lindenstraße | people: None | groups: [] | contact: None
needs: ['gas leak inspection', 'evacuation of building'] | follow_up: Do you know the house number on Lindenstraße? | lang: en
```

## 7. row 116 · critical · power_dependent_device · dispatch_now
> Oxygen machine battery dying, need power now. Kastanienallee 5, 1st floor, 2 people.

```
address: Kastanienallee 5, 1st floor | people: 2 | groups: ['medical_device'] | contact: None
needs: ['power for oxygen concentrator'] | follow_up: None | lang: en
```

## 8. row 76 · critical · power_dependent_device · dispatch_now
> hello yes um so we are on the evacuation list because of the bomb, we are at Eichenweg 22, and my wife she has an oxygen concentrator, the machine, and the power will be shut off when they clear the area I think? I don't know how long we will be out, maybe the whole day. She needs the oxygen constantly. What do we do? We are two people, me and her, she can't really walk far.

```
address: Eichenweg 22 | people: 2 | groups: ['disabled', 'medical_device'] | contact: None
needs: ['power for oxygen concentrator', 'transport with oxygen during evacuation'] | follow_up: None | lang: en
```

## 9. row 59 · high · evacuation_help · ask_followup
> Nachbar oben nicht gesehen, Evakuierung läuft, Tür zu, er ist gehörlos.

```
address: None | people: 1 | groups: ['disabled'] | contact: None
needs: ['help leaving the flat', 'welfare check'] | follow_up: In welcher Straße und Hausnummer wohnt der Nachbar? | lang: de
```

## 10. row 94 · high · vulnerable_person · ask_followup
> meine mutter ist allein zuhause seit 2 tagen kein strom kein telefon sie geht nicht ran ich hab angst dass ihr was passiert sie ist 84 und braucht ihre medikamente. bitte jemand hinfahren. sie wohnt im 2. og aber ich hab die straße grad net im kopf

```
address: None | people: 1 | groups: ['elderly'] | contact: None
needs: ['welfare check'] | follow_up: Wie heißt die Straße und Hausnummer, wo Ihre Mutter wohnt? | lang: de
```

## 11. row 118 · high · vulnerable_person · ask_followup
> hallo mein nachbar herr krüger 79 jahre ist seit 2 tagen nciht mehr rausgekommen im haus dunkel alles kalt er hat schonmal herzprobleme gewohnheit immer am morgen einkaufen zu gehen aber seit blackout nix gesehen hab mehrfach geklingelt keine antwort

```
address: None | people: 1 | groups: ['elderly'] | contact: None
needs: ['welfare check'] | follow_up: In welcher Straße und Hausnummer wohnt Herr Krüger? | lang: de
```

## 12. row 27 · high · missing_person · ask_followup
> mein nachbar unten im 1. stock der herr kranich, der is schon 3 tage nich gesehen worden, ich hab geklopft und angerufen, nix. er is gehbehindert und wohnt allein. es is eiskalt in den wohnungen jetzt. ich hab keine adresse parat, es is die wohnung wo immer die lampe im flur kaputt is, direkt neben mir. meine nummer 0176 55412398

```
address: None | people: 1 | groups: ['elderly', 'disabled'] | contact: 0176 55412398
needs: ['welfare check'] | follow_up: Wie heißen Straße und Hausnummer des Hauses? | lang: de
```

## 13. row 108 · high · missing_person · ask_followup
> meine tochter (5) hat sich bei der schwimmhalle von uns getrennt, wir suchen sie überall, sie trägt ein gelbes kleid und hat zwei zöpfe. es ist 38 grad, sie kann nicht lange in der sonne stehen. bitte was können wir tun?? 0157 33 99 12 45

```
address: None | people: 1 | groups: ['child'] | contact: 0157 33 99 12 45
needs: ['search for missing child'] | follow_up: Wo genau in der Schwimmhalle haben Sie Ihre Tochter zuletzt gesehen? | lang: de
```

## 14. row 60 · medium · supplies · refer_to_resource
> hallo, bei uns im haus ist seit dem sturm kein strom mehr und meine handy bat ist fast leer. brauche dringend eine möglichkeit zum laden. wohnne in der ahornallee 22, 2. etage. danke schonmal

```
address: Ahornallee 22, 2. Etage | people: None | groups: [] | contact: None
needs: ['phone charging'] | follow_up: None | lang: de
```

## 15. row 53 · medium · hazard · info_only
> in der schillerstrasse liegt ein großer ast auf der straße, glaub vom sturm gestern, blockiert den gehweg. keiner in gefahr soweit ich seh

```
address: Schillerstraße | people: None | groups: [] | contact: None
needs: ['clear fallen branch from pavement'] | follow_up: None | lang: de
```

## 16. row 145 · medium · information · info_only
> Wohnung im 3. OG, Kastanienallee, mein Sohn ist 6 und ich weiß nicht ob die Schule evakuiert wurde, wo bringe ich ihn hin?

```
address: Kastanienallee, 3. OG | people: 2 | groups: ['child'] | contact: None
needs: ['information about school evacuation'] | follow_up: None | lang: de
```

## 17. row 147 · medium · hazard · ask_followup
> Also ich war grad draußen, im Kastanienweg, da is ein großer Baum umgeknickt, liegt quer überm Gehweg und auf ner Leitung. Keine Ahnung ob das Stromkabel is. Niemand verletzt glaub ich. Kann sich mal jemand kümmern?

```
address: Kastanienweg | people: None | groups: [] | contact: None
needs: ['fallen tree removal', 'check downed line'] | follow_up: Können Sie eine Hausnummer in der Nähe nennen, damit wir die Stelle genau finden? | lang: de
```

## 18. row 68 · high · supplies · dispatch_now
> mein mann braucht insulin das gekühlt werden muss. wohnen Lindenstraße 9, 1. OG. strom seit 2 tagen weg, kühlschrank lauwarm. was können wir tun?? er spritzt morgens und abends, reicht noch bis morgen mittag. ich bin 68, er 71. telefon 0176 5567788

```
address: Lindenstraße 9, 1. OG | people: 2 | groups: ['elderly'] | contact: 0176 5567788
needs: ['cool storage for insulin'] | follow_up: <KEY MISSING> | lang: de
```

## 19. row 5 · high · evacuation_help · ask_followup
> hello, um, so, I'm calling for my mother, she lives on Kastanienallee, I don't know the number right now, sorry, she's bedridden and the fire brigade says everyone has to leave because of the flooding, but she can't walk at all, someone needs to come with a stretcher or something

```
address: Kastanienallee | people: 1 | groups: ['elderly', 'disabled'] | contact: None
needs: ['help leaving the flat', 'medical transport'] | follow_up: What is the exact house number and floor where your mother is? | lang: en
```

## 20. row 43 · high · evacuation_help · dispatch_now
> My grandmother lives at Lindenweg 22, 2nd floor, she is 88 and can barely walk, she uses a walker. They are evacuating the whole street because of the bomb, I'm at work and can't get to her. Her name is Margaret Weber, phone 0157 23456789. Please send someone to help her get out!

```
address: Lindenweg 22, 2nd floor | people: 1 | groups: ['elderly', 'disabled'] | contact: 0157 23456789
needs: ['help leaving the flat', 'transport out of evacuation zone'] | follow_up: None | lang: en
```

