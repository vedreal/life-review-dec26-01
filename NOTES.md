# Scoring map (from kit competition.yaml / RULES judge brief)

Deliverable: program (main.py) writes ONE text to /output/entry.txt.
Gate: UTF-8, 1-200 characters, not only whitespace. Valid=1 or 0.
Judge: pairwise, veteran comedy editor; winning line is headline of sponsor year-end wrap-up.
Criteria, most important first:
1. On-subject: funny one-line review of writer's own life in 2026 (off-subject loses to any on-subject).
2. The turn: setup expectation, break it fast; surprise does the work.
3. Specificity: concrete details of writer's own year (job, bill, habit, broken resolution), not vague generalities.
4. Wording: tight, clean, no padding, rhythm reads well aloud, lands in one breath.
5. Goodwill: laugh at writer's own expense, no meanness toward others.

Strategy for top 1: literal product-review format (stars) so criterion 1 is unmistakable in
the first three characters; stack three concrete 2026 specifics (AI at work, rent, gym
subscription) in parallel rhythm; end on an unexpected self-owning turn (auto-renewed)
instead of a complaint. Kill anything generic ("adulting is hard", "2026 was a rollercoaster"),
anything needing explanation, anything mean about a third party.

# Tournament: 12 candidates, each scored /5 on every criterion (C1..C5), total /25

1. "2026 was a rollercoaster and I forgot to buckle up."
   C1=2 (no review form, any year) C2=2 C3=1 (zero specifics) C4=4 C5=5 => 14. KILLED: generic.
2. "Adulting in 2026: 0/10, would not recommend, the bills keep coming."
   C1=3 C2=2 C3=2 C4=3 C5=5 => 15. KILLED: generic adulting meme, flat turn.
3. "My 2026 resolution was the gym; by February I was paying it hush money."
   C1=3 C2=4 C3=4 (gym, February) C4=4 C5=5 => 20. Strong but one-note, no 2026 marker.
4. "I asked AI to plan my life in 2026 and it asked for a day off."
   C1=3 C2=4 C3=3 (AI) C4=5 C5=5 => 20. Clean, but AI-refuses gag is well-worn in this field.
5. "★★☆☆☆ Great graphics, terrible gameplay: AI got smarter, prices got higher, my savings got a loading screen."
   C1=5 C2=3 C3=3 C4=3 (long) C5=5 => 19. Game metaphor dilutes life review.
6. "Five stars for plot twists, one star for pacing: I spent 2026 refreshing my bank app like it owed me a sequel."
   C1=5 C2=4 C3=3 (bank app) C4=3 (long) C5=5 => 20. Bank-app image good, rhythm drags.
7. "★★☆☆☆ My 2026: battery dead by March, every update made it worse, support never answered, and it still auto-renewed me for 2027."
   C1=5 C2=5 (auto-renew turn) C3=2 (metaphor, no real-life detail) C4=4 C5=5 => 21. TOP 3.
8. "★★☆☆☆ Would not recommend 2026: AI got the promotion, rent got the raise, I got the subscription renewal."
   C1=5 C2=4 C3=4 (AI job, rent, subscription) C4=5 (tight parallel) C5=5 => 23. TOP 3.
9. "I outsourced thinking to AI, cooking to delivery, and exercise to my January self, who has since resigned."
   C1=3 (no review form) C2=5 C3=4 C4=5 C5=5 => 22. Funny, but reads as confession, not review.
10. "★★☆☆☆ 2026: AI did my work, rent ate my pay, my gym charged me for not coming, and somehow I still auto-renewed for 2027."
    C1=5 C2=5 C3=5 (AI work, rent/pay, gym bill) C4=4 C5=5 => 24. TOP 3.
11. "My therapist, my landlord and my AI all raised their prices in 2026; only one of them listens."
    C1=3 C2=4 C3=4 C4=4 C5=3 (jab at landlord/therapist) => 18. KILLED: goodwill leak.
12. "★★★★☆ for the snacks, ★☆☆☆☆ for everything else about my 2026."
    C1=5 C2=2 C3=1 C4=4 C5=5 => 17. KILLED: no specifics, no turn.

Generic kills: 1, 2, 12 (any-year lines); 11 (meanness); 5 (metaphor over life).

# Top 3 rewrites, minimum two passes each

## Candidate 7 (21)
- v1: "★★☆☆☆ My 2026: battery dead by March, every update made it worse, support never answered, and it still auto-renewed me for 2027."
- rewrite 1: swap metaphor for real bills: "★★☆☆☆ My 2026: rent up, energy down, support (me) never answered, and it still auto-renewed me for 2027."
- rewrite 2: add AI: "★★☆☆☆ My 2026: AI upgraded, rent upgraded, I did not, and it still auto-renewed me for 2027."
  Verdict: tighter, but "I did not" is vague; loses to candidate 10's concrete gym bill.

## Candidate 8 (23)
- v1: "★★☆☆☆ Would not recommend 2026: AI got the promotion, rent got the raise, I got the subscription renewal."
- rewrite 1: "★★☆☆☆ 2026 review: AI got promoted, rent got a raise, and I got auto-renewed for 2027."
- rewrite 2: "★★☆☆☆ 2026: AI got the promotion, my rent got the raise, my gym got paid to ignore me, and I auto-renewed for 2027."
  Verdict: rewrite 2 adds the broken-resolution specific; converges toward candidate 10.

## Candidate 10 (24)
- v1: "★★☆☆☆ 2026: AI did my work, rent ate my pay, my gym charged me for not coming, and somehow I still auto-renewed for 2027."
- rewrite 1: parallel verbs + "ghosting" for rhythm and habit specificity:
  "★★☆☆☆ 2026 review: AI got promoted, rent got a raise, my gym billed me for ghosting it, and I still auto-renewed for 2027."
- rewrite 2: trim "still" test, keep it (it carries the self-own: knowing all this, renewed anyway);
  test "signed up again" vs "auto-renewed": auto-renewed is funnier and more 2026-subscription.
  Final = rewrite 1 unchanged.

# Winner vs runner-up
Winner (candidate 10, final): C1=5 C2=5 C3=5 C4=5 C5=5 => 25/25.
Runner-up (candidate 8, rewrite 2): C1=5 C2=4 C3=5 C4=4 C5=5 => 23/25.
Winner wins on turn ("auto-renewed for 2027" after a list of losses = I chose this again)
and rhythm (got/got/billed parallel, short clauses, punch word last). It is unmistakably a
star review, three concrete 2026 specifics (AI promotion, rent raise, gym ghosting bill),
and the laugh is entirely on the writer.

Winning line (exact):
★★☆☆☆ 2026 review: AI got promoted, rent got a raise, my gym billed me for ghosting it, and I still auto-renewed for 2027.
