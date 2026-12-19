"""Dictionary terms per concept, entered by hand on 19 Dec 2026 after reading each definition.

HEAD: a headword whose own definition matches the concept (the planned test).
TEXT: not a headword for this meaning, but the dictionary uses it with this meaning inside
      another definition. Added after the plan; always reported separately.
Not accepted: xawaare for velocity (defined as speed), xuddun for nucleus (Earth's core, navel),
bacrimin for pollination (defined as fertilisation), nabaadguur for erosion (defined as poor soil),
kisi and tiro-kisi for prime (odd number), milicsi for reflection (defined as a glance),
calaamad for symptom (any mark), deegaan for ecosystem (a tree, or new pasture).
Note: the dictionary defines lool twice, once as a line parallel to the equator and once as a
half circle through the poles. The first is used here, and dhig (pole to pole) for longitude.
"""
HEAD = {k: v.split("|") for k, v in (x.split("=") for x in """b01=unug
b02=hiddoside
b03=koromosoom
b04=footoosintasis
b05=borootiin
b06=bakteeriya
b07=fayras|fiirus
b08=insaym
b09=bu'
b10=xuub balaasmeed
b13=habdhis deegaan
b15=fangi
b16=faxlid
b17=neefsasho|neefsi
b18=dheefshiid
b19=taran|tarmid
b20=hidde|hiddo|dhaxal
b21=lafdhabarley
b22=naasley
b23=dulin
b25=silsilad cunto
d02=caabuq
d03=tallaal
d04=duumo
d05=qaaxo
d06=kansar
d07=kaadimacaan|sonkorow
d08=dhiigyari|dhiigyaraan
d09=hormoon
d10=faytamiin|fitamiin
d11=kelli
d12=beer
d13=sambab
d14=wadne
d15=maskax
d16=halbowle
d17=aroore|xidid
d19=qalfoof
d20=muruq
d21=cudur aqoonsi
d22=astaan
d23=safmar
d24=holac|barar
d25=jeermidile
g01=meere
g02=xiddig
g04=bah cadceed
g05=koon
g07=dayaxmadoobaad|qorraxmadoobaad
g08=dayaxgacmeed
g10=dhulgariir
g11=folkaano
g12=gibil|jawi
g13=cimilo
g14=abaar
g15=carroguur|rifan
g16=macdan
g17=dhadhaab|dhagax
g18=foosil
g19=dhulbare|dhulbar|badhe
g20=lool
g21=dhig
g22=qaarad
g23=badweyn
g24=biyo dhuleed
g25=huur
k01=atam
k02=moolikiyuul
k03=curiye
k04=iskudhis
k06=asiidh
k07=beys
k08=cusbo|milix
k09=elektaroon
k10=borotoon
k11=niyuuratoon
k12=ayoon
k13=isku god
k14=tusaal kalgalka
k15=dabar
k16=ogsajiin
k17=haydarojiin
k18=kaarboon
k19=naytarojiin
k20=milan
k21=iskujir
k23=ogsidhayn
k24=bir
k25=uumibax
m01=isle'eg
m02=jajab
m04=saddex xagal
m05=goobo
m06=laba jibbaarane|afargees
m07=laydi
m08=xagal
m09=bed
m10=mug
m11=wareeg
m12=dhexroor
m13=gacan
m14=isugeyn
m15=kalaggoyn
m16=iskudhufasho
m17=isuqaybin|qaybin
m18=celcelis
m20=aljebra
m21=joometeri
m22=doorsoome
m23=fansaar
m25=garaaf
p01=xoog
p02=tamar
p03=cuf
p04=culays|miisaan
p05=cuf isjiidad
p06=xawaare
p07=keynaan
p08=karaar
p09=koronto|danab
p10=qulqul
p11=kayd faraq
p12=caabbin
p13=birlab
p14=cadaadis
p15=heerkul
p16=kul|kulayl
p17=islis
p18=cufnaan
p19=hir|mawjad
p20=iftiin
p21=bikaaco
p23=awood
p24=wahsi
p25=shucaac|kaahfalid""".split("\n"))}
TEXT = {"b10": ["xuubka unugga"], "b11": ["nudo"], "b12": ["tadawur"], "b14": ["sinji"], "d01": ["difaaca jirka"],
        "d18": ["habdhis dareen wade"], "g06": ["tub"], "k05": ["falgal kiimikeed", "falgal kiimikaad"],
        "k22": ["dedejiye"], "m03": ["boqolkiiba"], "p20": ["ileys"]}
# Spellings and terms seen in web text that neither model nor the dictionary supplied.
EXTRA = {"b05": ["borootiin", "brootiin", "brotiin"], "b07": ["virus"], "b12": ["taddawur"], "b02": ["hidda side", "hidda wade"],
         "k16": ["oksijiin", "ogsijiin", "oksajiin"], "k11": ["nuyuutroon"], "d23": ["saf mar"], "d10": ["fiitamiin", "vitamin"],
         "m09": ["masaaxad"], "g08": ["satalayt", "satelite"], "d25": ["antibiyootik", "antibaayootig"], "m03": ["boqolley"]}
# Loanwords the matcher does not join to the dictionary's spelling of the same borrowed word.
# Used only for the sensitivity figure, never for the headline.
SPELLING = {"b04": ["fotosintesis"], "b08": ["anzaym", "enzaym", "ensaym"], "k01": ["atoom", "atom"], "k02": ["molikuyuul"],
            "k06": ["aasiid", "aysid"], "k09": ["electaroon"], "k10": ["protoon", "brooton"], "k11": ["niyuutroon", "neutroon", "niyuutaroon", "neytoroon"],
            "k16": ["ogsijiin", "oksijiin"], "k19": ["nitarojiin", "nitrojiin"], "k23": ["oksaydhayn", "ogsideyn", "oksaydheyn", "oksideyshan"],
            "g11": ["volkaano"], "m07": ["leydi"], "m20": ["aljabra"], "m21": ["joometari", "joomatari"]}
