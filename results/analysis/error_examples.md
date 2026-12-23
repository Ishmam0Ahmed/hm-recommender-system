# Error analysis: real validation-week examples

## Example: hit, heavy (26+) customer, age band 50-59, 48 past purchases
**Recently bought:** 2020-09-15 SPORT Malaga tank (Vest top, Black); 2020-09-15 SPORT Malaga tank (Vest top, Black); 2020-09-15 SPORT Malaga tank (Vest top, Black); 2020-09-12 LOGG Citrine dress (Dress, Dark Pink); 2020-09-12 Velvet scrunchie (Hair string, Orange); 2020-07-30 LOGG Citrine dress (Dress, Dark Blue); 2020-07-30 ED Husky dress (Dress, Black); 2020-07-17 DIV+ Brandy Party denim (Jacket, Light Grey)

**Actually bought in the validation week:**
- LOGG Barcelona tunic dress (Dress, Black): not retrieved by any source
- HM+ Tina dress (Dress, Black): HIT at rank 8

**Ranker's top 12:**
1. SPORT Malaga tank (Vest top, Black) [Buy-again] score 2.05: You bought this 3x before (last 1 days ago). Strongest model signals: time since you bought it, recently bought by you.
2. LOGG Citrine dress (Dress, Dark Pink) [Buy-again] score 0.27: You bought this 1x before (last 4 days ago). Strongest model signals: time since you bought it, recently bought by you.
3. LOGG Citrine dress (Dress, Black) [Item-to-item CF, ALS, Two-tower] score -0.22: Same product as one you bought, in another colour. Often bought together with “LOGG Citrine dress”, which you bought. Strongest model signals: two-tower taste match, same product in another colour.
4. SPORT Mist loose tank (Vest top, Dark Grey) [Item-to-item CF] score -0.24: Often bought together with “SPORT Malaga tank”, which you bought. Strongest model signals: bought together with your items, two-tower taste match.
5. SPORT Karin padded bra. (Other accessories, Black) [Item-to-item CF, ALS] score -0.30: Often bought together with “SPORT Malaga tank”, which you bought. Strongest model signals: bought together with your items, two-tower taste match.
6. Velvet scrunchie (Hair string, Orange) [Buy-again] score -0.38: You bought this 1x before (last 4 days ago). Strongest model signals: time since you bought it, recently bought by you.
7. DIV+ Audrey (Dress, Black) [ALS, Two-tower] score -0.75: Close to your taste profile (embedding retrieval). Strongest model signals: two-tower taste match, BPR taste match.
8. HIT HM+ Tina dress (Dress, Black) [Two-tower] score -0.82: Close to your taste profile (embedding retrieval). Strongest model signals: two-tower taste match, selling fast this week.
9. ED Honey PU dress (Dress, Black) [Two-tower] score -0.98: Close to your taste profile (embedding retrieval). Strongest model signals: two-tower taste match, BPR taste match.
10. LOGG Citrine dress (Dress, Dark Yellow) [Item-to-item CF] score -1.13: Same product as one you bought, in another colour. Often bought together with “LOGG Citrine dress”, which you bought. Strongest model signals: same product in another colour, two-tower taste match.
11. SPORT Havana HW tights (Leggings/Tights, Black) [ALS] score -1.21: Same product as one you bought, in another colour. Strongest model signals: same product in another colour, two-tower taste match.
12. Velvet scrunchie (Hair ties, Black) [ALS] score -1.21: Same product as one you bought, in another colour. Strongest model signals: same product in another colour, selling fast this week.

## Example: hit, heavy (26+) customer, age band 60+, 250 past purchases
**Recently bought:** 2020-08-27 Harrison short sleeve top CN (Top, Black); 2020-08-27 Harrison short sleeve top CN (Top, Black); 2020-08-27 Hilton (Cardigan, Grey); 2020-08-19 FRAME Easy Care TVP (Shirt, White); 2020-08-19 Nicky long. (Vest top, Black); 2020-08-19 TD Hugo Stretch PQ (Shirt, Light Blue); 2020-08-19 Control Top 30 den 1p Tights (Leggings/Tights, Black); 2020-08-19 Control Top 30 den 1p Tights (Leggings/Tights, Black)

**Actually bought in the validation week:**
- Lucy blouse (Shirt, Beige): HIT at rank 5
- Atomic Wrap Sweater (Sweater, Black): retrieved, ranked 44
- Golbat Wool Coat (Jacket, Light Beige): not retrieved by any source

**Ranker's top 12:**
1. Amelie (T-shirt, Black) [ALS, Two-tower, Popular in age band] score 0.29: Popular with customers aged 60+ last week. Strongest model signals: selling fast this week, two-tower taste match.
2. Hilton (Cardigan, Grey) [Buy-again, ALS, Two-tower] score 0.22: You bought this 1x before (last 20 days ago). Strongest model signals: selling fast this week, time since you bought it.
3. Columbo Dress (Top, Black) [Popular in age band] score 0.21: Popular with customers aged 60+ last week. Strongest model signals: selling fast this week, trending up.
4. Pixie PU (Trousers, Beige) [Two-tower, Popular in age band] score 0.16: Popular with customers aged 60+ last week. Strongest model signals: selling fast this week, trending up.
5. HIT Lucy blouse (Shirt, Beige) [Popular (last week)] score 0.10: Same product as one you bought, in another colour. #9 best-seller last week. Strongest model signals: trending up, selling fast this week.
6. Harrison short sleeve top CN (Top, Black) [Buy-again, ALS, Two-tower] score 0.09: You bought this 2x before (last 20 days ago). Strongest model signals: selling fast this week, time since you bought it.
7. Ohlsson (Sweater, Beige) [Popular (last week), Popular in age band] score 0.05: #4 best-seller last week. Strongest model signals: trending up, selling fast this week.
8. Pluto RW slacks (1) (Trousers, Black) [Two-tower, Popular in age band] score 0.05: Popular with customers aged 60+ last week. Strongest model signals: selling fast this week, two-tower taste match.
9. Hilton (Cardigan, Light Purple) [Popular in age band] score 0.04: Same product as one you bought, in another colour. Popular with customers aged 60+ last week. Strongest model signals: trending up, selling fast this week.
10. Jackie cable vest (Sweater, Off White) [Popular (last week), Popular in age band] score -0.00: #3 best-seller last week. Strongest model signals: selling fast this week, trending up.
11. Stacey (Cardigan, Black) [Two-tower] score -0.01: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
12. Pixie PU (Trousers, Beige) [Two-tower, Popular in age band] score -0.03: Popular with customers aged 60+ last week. Strongest model signals: selling fast this week, your shopping recency.

## Example: ranking miss, heavy (26+) customer, age band <20, 28 past purchases
**Recently bought:** 2020-07-08 Julia RW Skinny Denim TRS (Trousers, Dark Grey); 2020-07-08 FIG TANK (Vest top, Black); 2020-07-08 Ozzy  HW Denim Shorts (Shorts, Black); 2020-06-24 Maja HW  WovenTRS (Trousers, Black); 2020-06-24 Olga Tank TVP (Vest top, Light Yellow); 2020-06-22 RONNY R-NECK (T-shirt, Dark Green); 2020-06-22 Jade Trash HW Skinny Denim TRS (Trousers, Light Blue); 2020-06-22 Maja HW  WovenTRS (Trousers, Black)

**Actually bought in the validation week:**
- Sally Structure TVP (Sweater, Dark Red): not retrieved by any source
- Victorville HW Pull-on TRS (Trousers, Black): retrieved, ranked 18
- COZY DORRI TOP (Sweater, White): not retrieved by any source
- Maja cargo Slim HW Denim (Trousers, Dark Grey): not retrieved by any source
- Antonia heavy t-shirt (T-shirt, Grey): not retrieved by any source
- Banksy Sneaker (Sneakers, White): not retrieved by any source
- Cusco Embroided Sweater (Sweater, Black): not retrieved by any source

**Ranker's top 12:**
1. Maja HW  WovenTRS (Trousers, Black) [Buy-again, ALS] score 1.80: You bought this 3x before (last 84 days ago). Strongest model signals: you bought it before, your shopping recency.
2. Jade Trash HW Skinny Denim TRS (Trousers, Black) [Item-to-item CF, ALS, Two-tower] score 1.17: Same product as one you bought, in another colour. Often bought together with “Jade Trash HW Skinny Denim TRS”, which you bought. Strongest model signals: same product in another colour, selling fast this week.
3. Jade HW Skinny Denim TRS (Trousers, Black) [Item-to-item CF, ALS, Two-tower] score 0.69: Often bought together with “Maja HW  WovenTRS”, which you bought. Strongest model signals: two-tower taste match, selling fast this week.
4. Luna skinny RW (Trousers, Black) [ALS] score 0.65: You bought this 1x before (last 308 days ago). Strongest model signals: selling fast this week, time since you bought it.
5. Jade HW Skinny Denim TRS (Trousers, Light Blue) [ALS, Two-tower, Popular in age band] score 0.61: Popular with customers aged <20 last week. Strongest model signals: selling fast this week, two-tower taste match.
6. Perrie Slim Mom Denim TRS (Trousers, Blue) [Two-tower, Popular (last week), Popular in age band] score 0.56: #5 best-seller last week. Strongest model signals: selling fast this week, two-tower taste match.
7. Jade HW Skinny Denim TRS (Trousers, Black) [Two-tower] score 0.46: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
8. Kady Mock Neck Sweater TVP (Sweater, White) [Popular in age band] score 0.33: Popular with customers aged <20 last week. Strongest model signals: trending up, selling fast this week.
9. Jade HW Skinny Denim TRS (Trousers, Dark Blue) [ALS, Two-tower] score 0.27: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, two-tower taste match.
10. Julia RW Skinny Denim TRS (Trousers, Black) [ALS] score 0.25: Same product as one you bought, in another colour. Strongest model signals: same product in another colour, selling fast this week.
11. Jade Trash HW Skinny Denim TRS (Trousers, Dark Blue) [Buy-again, Two-tower] score 0.23: You bought this 1x before (last 86 days ago). Strongest model signals: two-tower taste match, your shopping recency.
12. Maja HW  WovenTRS (Trousers, Beige) [Item-to-item CF] score 0.23: Same product as one you bought, in another colour. Often bought together with “Maja HW  WovenTRS”, which you bought. Strongest model signals: same product in another colour, bought together with your items.

## Example: ranking miss, regular (6-25) customer, age band 25-29, 10 past purchases
**Recently bought:** 2020-09-11 Flirt mini (Sweater, Light Beige); 2020-09-11 Jenna (Blazer, Dark Grey); 2019-12-23 Samantha Push Melbourne (Bra, Black); 2019-12-23 Samantha Push Melbourne (Bra, Dark Red); 2019-11-07 Maltese trow on cardigan (Cardigan, Light Grey); 2019-09-24 Samantha Push Melbourne (Bra, Black); 2019-09-24 Cat Tee. (T-shirt, Black); 2019-09-17 Samantha Push Melbourne (Bra, Dark Red)

**Actually bought in the validation week:**
- Darby blouse (Blouse, Black): not retrieved by any source
- Milk RW slack (Trousers, Black): retrieved, ranked 28

**Ranker's top 12:**
1. Jenna (Blazer, Dark Grey) [Buy-again, ALS, BPR] score 2.18: You bought this 1x before (last 5 days ago). Strongest model signals: time since you bought it, how much you shopped this month.
2. Flirt mini (Sweater, Light Beige) [Buy-again, ALS, BPR] score 2.04: You bought this 1x before (last 5 days ago). Strongest model signals: time since you bought it, how much you shopped this month.
3. Osman crew (Sweater, Off White) [Item-to-item CF, ALS, BPR] score 0.35: Often bought together with “Flirt mini”, which you bought. Strongest model signals: selling fast this week, bought together with your items.
4. Jenna (Blazer, Beige) [Item-to-item CF, ALS] score 0.34: Same product as one you bought, in another colour. Often bought together with “Jenna”, which you bought. Strongest model signals: same product in another colour, bought together with your items.
5. Morris (Sweater, Off White) [Item-to-item CF, ALS, BPR, Popular in age band] score 0.08: Often bought together with “Flirt mini”, which you bought. Popular with customers aged 25-29 last week. Strongest model signals: selling fast this week, proposed by several sources.
6. Bama1 (Sweater, Off White) [Item-to-item CF, ALS, BPR] score 0.05: Often bought together with “Flirt mini”, which you bought. Strongest model signals: selling fast this week, trending up.
7. Pink HW barrel (Trousers, Light Beige) [Item-to-item CF, ALS, BPR, Popular (last week), Popular in age band] score -0.05: Often bought together with “Flirt mini”, which you bought. #2 best-seller last week. Strongest model signals: trending up, selling fast this week.
8. Sandy (Sweater, Beige) [Item-to-item CF, ALS] score -0.09: Often bought together with “Flirt mini”, which you bought. Strongest model signals: selling fast this week, bought together with your items.
9. Jasba jersey  shacket (Blazer, Light Beige) [ALS] score -0.16: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, how new the item is.
10. Lava (Sweater, Off White) [Item-to-item CF] score -0.16: Often bought together with “Flirt mini”, which you bought. Strongest model signals: selling fast this week, trending up.
11. Osman (Sweater, Light Beige) [BPR] score -0.29: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, trending up.
12. Morris (Sweater, Black) [Item-to-item CF] score -0.36: Often bought together with “Flirt mini”, which you bought. Strongest model signals: selling fast this week, bought together with your items.

## Example: retrieval miss, heavy (26+) customer, age band 20-24, 29 past purchases
**Recently bought:** 2020-08-20 Trailmix Seamless bralette (Bra, Black); 2020-08-20 STRONG HW seamless tights (Leggings/Tights, Greenish Khaki); 2020-08-20 Bounce seamless Cropped LS (Top, Black); 2020-06-05 Railey Top (Vest top, Dark Orange); 2020-06-05 Gold Coast (Dress, Dark Turquoise); 2020-05-18 Straight HW ankle Femme (Trousers, Light Blue); 2020-05-18 Skinny H.W Ankle Queens (Trousers, Light Blue); 2020-05-18 Curvy Jeggings HW Ankle (Trousers, Black)

**Actually bought in the validation week:**
- PAUL R-NECK SLIM (Sweater, Black): not retrieved by any source
- Slim 5pkt Lowprice (Trousers, Black): not retrieved by any source
- SEBASTIAN REGULAR ROLLNECK (Sweater, Black): not retrieved by any source
- MINERAL CREW(1) (Sweater, Dark Beige): not retrieved by any source
- HENDRICKS CREWNECK (Sweater, Dark Blue): new item (never sold before)
- Bruce skinny 5 pkt fancy (Trousers, Yellowish Brown): not retrieved by any source
- Florida skirt (Skirt, Dark Beige): not retrieved by any source
- Dag Tank (Vest top, Black): not retrieved by any source

**Ranker's top 12:**
1. STRONG HW seamless tights (Leggings/Tights, Black) [Item-to-item CF, ALS, BPR, Two-tower, Popular (last week), Popular in age band] score 1.43: Same product as one you bought, in another colour. Often bought together with “Bounce seamless Cropped LS”, which you bought. #8 best-seller last week. Strongest model signals: same product in another colour, selling fast this week.
2. STRONG HW seamless tights (Leggings/Tights, Greenish Khaki) [Buy-again, ALS, BPR, Two-tower] score 0.76: You bought this 1x before (last 27 days ago). Strongest model signals: selling fast this week, two-tower taste match.
3. Strong seamless v-neck bralett (Top, Greenish Khaki) [Item-to-item CF, ALS, BPR, Two-tower] score 0.74: Often bought together with “STRONG HW seamless tights”, which you bought. Strongest model signals: bought together with your items, proposed by several sources.
4. Curvy Jeggings HW Ankle (Trousers, Black) [Buy-again] score 0.51: You bought this 2x before (last 121 days ago). Strongest model signals: you bought it before, your shopping recency.
5. Bounce seamless Cropped LS (Top, Black) [Item-to-item CF, ALS] score 0.30: Same product as one you bought, in another colour. Often bought together with “Bounce seamless Cropped LS”, which you bought. Strongest model signals: same product in another colour, bought together with your items.
6. LANA seamless HW tigths (Leggings/Tights, Black) [ALS, BPR, Two-tower] score 0.20: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, two-tower taste match.
7. Trailmix seamless bralette (C) (Bra, Black) [BPR] score 0.17: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, trending up.
8. Paros Cropped Inbuild Bra Tank (Vest top, Black) [Item-to-item CF, ALS, BPR, Two-tower] score 0.14: Often bought together with “Trailmix Seamless bralette”, which you bought. Strongest model signals: selling fast this week, proposed by several sources.
9. Strong seamless v-neck bralett (Top, Black) [Item-to-item CF, ALS, Two-tower] score 0.13: Often bought together with “Bounce seamless Cropped LS”, which you bought. Strongest model signals: selling fast this week, proposed by several sources.
10. STRONG HW seamless tights (Leggings/Tights, White) [Item-to-item CF, ALS, BPR] score 0.06: Same product as one you bought, in another colour. Often bought together with “STRONG HW seamless tights”, which you bought. Strongest model signals: same product in another colour, selling fast this week.
11. Sunspot Seamless Crop Top (Vest top, Black) [ALS, Two-tower] score 0.01: Close to your taste profile (embedding retrieval). Strongest model signals: trending up, selling fast this week.
12. Bounce seamless Cropped LS (Top, Black) [Buy-again, Item-to-item CF, ALS, BPR] score 0.00: You bought this 1x before (last 27 days ago). Often bought together with “STRONG HW seamless tights”, which you bought. Strongest model signals: selling fast this week, proposed by several sources.

## Example: retrieval miss, regular (6-25) customer, age band 25-29, 21 past purchases
**Recently bought:** 2020-07-24 Charlotte Unpadded Wire (Bra, Black); 2020-07-24 Straight HW ankle Femme (Trousers, Light Blue); 2020-07-24 Straight HW ankle Femme (Trousers, Light Blue); 2020-07-24 Spice Girl 3p Micro Brazilian (Underwear bottom, Light Pink); 2020-07-24 Stockholm linen tunic (Dress, Light Turquoise); 2020-06-23 AMY TSHIRT (T-shirt, Light Green); 2020-06-23 Sunday top (Vest top, Yellowish Brown); 2020-06-18 Katja Dress (Dress, Black)

**Actually bought in the validation week:**
- CHARLIE SKIRT S.2 (Skirt, Light Pink): not retrieved by any source
- Clingy Dress (Dress, Beige): not retrieved by any source
- Claudine rib t-shirt (T-shirt, White): not retrieved by any source
- Laila Ballerina (Ballerinas, Black): not retrieved by any source
- Shorts HW Marley (Shorts, Blue): not retrieved by any source
- Panda Ballerina (Ballerinas, Black): not retrieved by any source
- Maine Linen (Blouse, White): not retrieved by any source

**Ranker's top 12:**
1. Pink HW barrel (Trousers, Light Beige) [Two-tower, Popular (last week), Popular in age band] score 0.34: #2 best-seller last week. Strongest model signals: trending up, selling fast this week.
2. Jackie cable vest (Sweater, Off White) [Two-tower, Popular (last week), Popular in age band] score 0.07: #3 best-seller last week. Strongest model signals: selling fast this week, trending up.
3. Perrie Slim Mom Denim TRS (Trousers, Blue) [ALS, Two-tower, Popular (last week), Popular in age band] score -0.15: #5 best-seller last week. Strongest model signals: selling fast this week, proposed by several sources.
4. Morris (Sweater, Off White) [Two-tower, Popular in age band] score -0.18: Popular with customers aged 25-29 last week. Strongest model signals: selling fast this week, your shopping recency.
5. Pixie PU (Trousers, Beige) [Two-tower] score -0.21: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
6. Mom Fit Ultra HW (Trousers, Blue) [ALS, Two-tower] score -0.26: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
7. Straight HW ankle Femme (Trousers, Black) [Item-to-item CF, ALS] score -0.27: Same product as one you bought, in another colour. Often bought together with “Straight HW ankle Femme”, which you bought. Strongest model signals: same product in another colour, bought together with your items.
8. Pluto RW slacks (1) (Trousers, Black) [Two-tower, Popular (last week)] score -0.33: #6 best-seller last week. Strongest model signals: selling fast this week, your shopping recency.
9. Charlotte Unpadded Wire (Bra, White) [Item-to-item CF, ALS, BPR] score -0.33: Same product as one you bought, in another colour. Often bought together with “Charlotte Unpadded Wire”, which you bought. Strongest model signals: same product in another colour, bought together with your items.
10. Ohlsson (Sweater, Beige) [Popular (last week), Popular in age band] score -0.34: #4 best-seller last week. Strongest model signals: trending up, selling fast this week.
11. Sadie Shirt (Shirt, White) [Two-tower] score -0.35: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
12. Pixie PU (Trousers, Black) [Two-tower] score -0.39: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.

## Example: cold-start, cold (0) customer, age band 25-29, 0 past purchases
**Recently bought:** nothing (cold start)

**Actually bought in the validation week:**
- Morris (Sweater, Off White): HIT at rank 6
- Iris LS TPP (Top, Orange): not retrieved by any source
- Lava (Sweater, Off White): not retrieved by any source

**Ranker's top 12:**
1. STRONG HW seamless tights (Leggings/Tights, Black) [Two-tower, Popular (last week), Popular in age band] score 0.06: #8 best-seller last week. Strongest model signals: selling fast this week, your shopping recency.
2. Pink HW barrel (Trousers, Light Beige) [Popular (last week), Popular in age band] score 0.02: #2 best-seller last week. Strongest model signals: selling fast this week, your shopping recency.
3. Highwaist 30 den 1p Tights (Leggings/Tights, Black) [Popular in age band] score 0.01: Popular with customers aged 25-29 last week. Strongest model signals: selling fast this week, your shopping recency.
4. Ivory ch brazilian 5pk (Underwear bottom, Black) [Two-tower] score -0.05: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
5. Jade HW Skinny Denim TRS (Trousers, Black) [Two-tower] score -0.05: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
6. HIT Morris (Sweater, Off White) [Popular in age band] score -0.07: Popular with customers aged 25-29 last week. Strongest model signals: selling fast this week, your shopping recency.
7. SUPREME RW tights (Unknown, Black) [Two-tower] score -0.08: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
8. Henry polo. (1) (Sweater, Black) [Popular (last week)] score -0.09: #11 best-seller last week. Strongest model signals: selling fast this week, your shopping recency.
9. Ohlsson (Sweater, Beige) [Popular (last week), Popular in age band] score -0.09: #4 best-seller last week. Strongest model signals: selling fast this week, your shopping recency.
10. STRONG HW seamless tights (Leggings/Tights, Greenish Khaki) [Two-tower] score -0.09: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
11. 7p Basic Shaftless (Socks, White) [Two-tower] score -0.09: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
12. Pluto RW slacks (1) (Trousers, Black) [Two-tower, Popular (last week)] score -0.12: #6 best-seller last week. Strongest model signals: selling fast this week, your shopping recency.

## Example: cold-start, cold (0) customer, age band 20-24, 0 past purchases
**Recently bought:** nothing (cold start)

**Actually bought in the validation week:**
- Kady Mock Neck Sweater TVP (Sweater, White): not retrieved by any source
- Rooney Dress (Dress, Dark Red): not retrieved by any source
- Hilton (Cardigan, Light Purple): not retrieved by any source
- Megan Hoodie Price Item (Sweater, Light Green): not retrieved by any source

**Ranker's top 12:**
1. STRONG HW seamless tights (Leggings/Tights, Black) [Two-tower, Popular (last week), Popular in age band] score 0.09: #8 best-seller last week. Strongest model signals: selling fast this week, your shopping recency.
2. Pink HW barrel (Trousers, Light Beige) [Popular (last week), Popular in age band] score 0.07: #2 best-seller last week. Strongest model signals: selling fast this week, your shopping recency.
3. RICHIE HOOD (Hoodie, White) [Two-tower, Popular in age band] score 0.05: Popular with customers aged 20-24 last week. Strongest model signals: selling fast this week, your shopping recency.
4. RICHIE HOOD (Hoodie, Black) [Two-tower] score 0.04: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
5. Jackie cable vest (Sweater, Off White) [Popular (last week), Popular in age band] score 0.04: #3 best-seller last week. Strongest model signals: selling fast this week, your shopping recency.
6. Becka hoodie (Hoodie, Black) [Two-tower] score 0.03: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
7. Jade HW Skinny Denim TRS (Trousers, Black) [Two-tower, Popular in age band] score -0.02: Popular with customers aged 20-24 last week. Strongest model signals: selling fast this week, your shopping recency.
8. Sadie Shirt (Shirt, White) [Two-tower] score -0.04: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
9. Henry polo. (1) (Sweater, Black) [Popular (last week)] score -0.06: #11 best-seller last week. Strongest model signals: selling fast this week, your shopping recency.
10. Jade HW Skinny Denim TRS (Trousers, Light Blue) [Two-tower] score -0.06: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
11. 7p Basic Shaftless (Socks, White) [Two-tower] score -0.07: Close to your taste profile (embedding retrieval). Strongest model signals: selling fast this week, your shopping recency.
12. Perrie Slim Mom Denim TRS (Trousers, Blue) [Two-tower, Popular (last week), Popular in age band] score -0.09: #5 best-seller last week. Strongest model signals: selling fast this week, your shopping recency.
