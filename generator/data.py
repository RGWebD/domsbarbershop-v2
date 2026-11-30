NAME="Dom's Barbershop"; GNAME="Dom's Barber Shop"
STREET="17 Old Kings Rd N, Suite P"; CITY="Palm Coast"; REGION="FL"; ZIP="32137"
ADDR=f"{STREET}, {CITY}, {REGION} {ZIP}"
LAT=29.5576773; LNG=-81.2195336
PHONE="(386) 446-1566"; TEL="+13864461566"
GMAPS="https://www.google.com/maps/place/Dom's+Barber+Shop/@29.5576773,-81.2195336,17z/"
DIRS="https://www.google.com/maps/dir/?api=1&destination=29.5576773,-81.2195336"
MAPEMBED="https://maps.google.com/maps?q=29.5576773,-81.2195336&z=17&output=embed"
OLDSITE="https://domsbarbershoppalmcoast.com/"
RATING="4.7"; RCOUNT=184
OWNER="Dominic DiGirolamo"
BARBERS=["Dom","Joey","Steve","Dominic"]
# day index 0=Sun..6=Sat ; (open,close) minutes
HOURS={1:(480,1140),2:(480,1020),3:(480,1020),4:(480,1020),5:(480,1020)}
HOURS_ROWS=[("Monday","8 AM – 7 PM"),("Tuesday","8 AM – 5 PM"),("Wednesday","8 AM – 5 PM"),("Thursday","8 AM – 5 PM"),("Friday","8 AM – 5 PM"),("Saturday","Closed"),("Sunday","Closed")]
# reviews: name, age (as of Nov 30 2026), text, owner reply
REVIEWS=[
 ("David \u201cEl Davo\u201d Gillespie","a month ago","I was visiting from the 51st state. I asked them to make me 1/2 as good looking as the handsome devils working there. Steve was able to do that in only 30 minutes! That can be taken both ways. Good place for a haircut and a few stories. Nice to support a longtime family business.","Thanks, David! \U0001F60E\U0001F44D\U0001F488"),
 ("Kyle Conkle","3 months ago","I just moved to the area and just wanted a basic barber. I went today and the moment I walked in I was sitting on The barbers chair. Dominic was amazing, he was very particular and very precise. He was very friendly but didn't talk a lot which is fine because I'm not a talker either, so we we're a good match.i'll definitely be back.","Thanks for the great review Kyle! \U0001F60E\U0001F44D\U0001F488 Welcome to town."),
 ("Jack Cox","2 months ago","I searched for a good barber shop. Most of the time you get poor to fair. I was concerned because as an old person not many barbers cut old man's haircut. I walked in and seen nothing but old men. Grey hair on the floor. I felt at ease. \u2026","Thanks, Jack! \U0001F60E\U0001F44D\U0001F488"),
]
SNIPPETS=["Friendly staff, great haircut, and great price!","Excellent service, great hair cut, nice fellas."]
# services: id, name, peg text, icon, blurb, sources, photo
SERVICES=[
 ("mens","Men\u2019s haircuts","MEN'S CUTS","shears","The shop\u2019s bread and butter. Their website says they specialize in men\u2019s and boys\u2019 haircuts, and Google describes \u201cquality barber haircuts and shaves at affordable prices.\u201d",["Their website","Google description"],"chair"),
 ("boys","Boys\u2019 haircuts","BOYS' CUTS","comb","Bring the kids along. Boys\u2019 cuts are part of what the shop says it specializes in, and Google lists the shop as good for kids.",["Their website","Google: good for kids"],None),
 ("senior","Senior cuts","SENIOR CUTS","clippers","A regular stop for Palm Coast\u2019s seniors. One Google reviewer wrote in November 2026 that his senior cut was $17.00 and called it \u201ca great value.\u201d Call for current prices.",["Customer review"],"elder"),
 ("shaves","Shaves","SHAVES","razor","Old-school shaves are on the menu, per the shop\u2019s Google description: \u201cquality barber haircuts and shaves.\u201d",["Google description"],None),
 ("beard","Beard trims","BEARD TRIMS","comb2","Keep it tidy between cuts. \u201cBeard trim\u201d comes up as a topic in the shop\u2019s Google reviews. Ask at the chair.",["Google review topics"],None),
]
