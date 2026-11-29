# Content pack 9 (30 Nov 2026, AEST). Every fact here was checked against the cited official page on 30 Nov 2026.
# Skipped again: TikTok, eBay, Airbnb/Uber, Etsy/Patreon/Signal, Origin Energy, deathnotification.gov.au (see packs 6-8).
# Skipped this run: Afterpay (help centre 403 to every fetch), Garmin (no official deceased-user help page found; only
# general privacy/account-deletion pages), Shopify (only community threads and third-party blogs, no official deceased-owner page),
# Fitbit (now folded into Google's deceased-user process, already covered on the Google pages).
# VicRoads: the old per-topic URLs now redirect to one "Deceased estates" page, which is what we cite. The statutory declaration
# estate-value limit is quoted from that page ($32,470); VicRoads' older Deceased estates pack PDF shows a different figure.
# Refreshed: Queensland car rego/licence guide (TMR registration and licence-surrender pages re-checked: free joint transfer,
# 30-day survival period, F4778 by mail to Emerald, refund cheque up to 15 working days) and the Spotify page (7-day
# reactivation window re-checked).
DATE="2026-11-30"; CHK="30 Nov 2026"
VIC_DE=("VicRoads: Deceased estates","https://www.vicroads.vic.gov.au/buy-sell-transfer/other-transfers/deceased-estates")
VIC_TF=("VicRoads: Transfer of registration from a deceased estate form (PDF)","https://edge.sitecorecloud.io/stategovernc45d-cftw-production-c9ca/media/Project/TransportWebsite/Forms/application-for-transfer-of-registration-from-deceased-estate.pdf")
WA_DE=("Transport WA: Transfer a vehicle licence from a deceased estate","https://transport.wa.gov.au/licensing/vehicle/buy-sell-transfer/deceased-estate")
WA_E172=("Transport WA: Declaration of Deceased Estate (Form E172) (PDF)","https://www.transport.wa.gov.au/getmedia/6C5F936D-8B3D-4D95-9556-AE421726C370/lbu_f_dl_e172_deceasedestates.pdf")
WA_DEC=("Transport WA: Deceased estates (driver's licence and boats)","https://www.transport.wa.gov.au/about-us/grants-subsidies/deceased-estates")
WA_GOV=("WA Government: Changing vehicle ownership when someone dies","https://www.wa.gov.au/government/multi-step-guides/what-do-when-someone-dies-alpha-stage/cancel-services-and-notify-organisations/changing-vehicle-ownership-when-someone-dies")
SA_DE=("SA.GOV.AU: Transfer vehicle registration for a deceased estate","https://www.sa.gov.au/topics/driving-and-transport/registration/vehicle-registration/transfers/transferring-vehicle-registration-for-a-deceased-estate")
SA_RV=("RevenueSA: Stamp duty on vehicles, exemptions and relief","https://revenuesa.sa.gov.au/stamp-duty-vehicles/exemptions-and-relief")
AUDA_LR=(".au Domain Administration (auDA): .au Domain Administration Rules: Licensing","https://www.auda.org.au/au-domain-names/au-rules-and-policies/au-domain-administration-rules-licensing-2/")
AUDA_MG=("auDA: Manage your .au domain name","https://www.auda.org.au/au-domain-names/manage-your-au-domain-name/")
AUDA_CT=("auDA: Contact us","https://www.auda.org.au/about-auda/contact-us/")
TMR=["https://www.qld.gov.au/transport/registration/transfer/deceased-estate","https://www.qld.gov.au/transport/licensing/driver-licensing/surrender"]
SPOT=["https://support.spotify.com/au/article/how-can-i-close-my-spotify-account/"]
CHECKED_AT={u:CHK for _,u in [VIC_DE,VIC_TF,WA_DE,WA_E172,WA_DEC,WA_GOV,SA_DE,SA_RV,AUDA_LR,AUDA_MG,AUDA_CT]}
CHECKED_AT.update({u:CHK for u in TMR+SPOT})

VIC=("vehicle-registration-after-death-victoria","Transfer or cancel a Victorian car registration after a death",
 "In Victoria, the estate's authorised representative settles everything with VicRoads, ideally in one visit to a Customer Service Centre (no appointment needed). First notify VicRoads of the death with a death certificate or similar document, then prove you're the authorised representative in person (will, probate, letters of administration, a solicitor's letter or, for estates under $32,470, a statutory declaration). Then transfer each vehicle with the 'Transfer of registration from a deceased estate' form, or cancel it. A transfer to the spouse or partner needs no roadworthy certificate and no fees; other transfers may need a roadworthy, the transfer fee and motor vehicle duty. Surrender the driver licence too; the estate may get a refund.",
 ["Notify VicRoads of the death with an original or certified copy of a Births, Deaths and Marriages death certificate, an interim death certificate, a coroner's court letter or form confirming the person's full name, date of birth and date of death, or an English (or NAATI-translated) overseas death certificate. Do this in person at a Customer Service Centre, or by post (certified copy only) to VicRoads, GPO Box 1644, Melbourne VIC 3001.",
  "Establish the authorised representative, in person at a Customer Service Centre, with an original or certified copy of the relevant section of the will, a grant of probate, letters of administration, a solicitor's letter on letterhead saying they represent the estate, or (if the estate is worth less than $32,470) VicRoads' statutory declaration for the administration of a deceased estate. With more than one executor or administrator, bring a letter signed by all of them nominating you.",
  "For each vehicle, complete the 'Transfer of registration from a deceased estate' form: the authorised representative is the disposer and the new registered operator is the acquirer. The form says to lodge it within 90 days of becoming the authorised representative.",
  "Before you go, check the registration is current and the car isn't reported stolen or written off. The acquirer needs a Victorian driver licence or VicRoads customer number, or must attend with evidence of identity.",
  "Work out what's payable. To the spouse or partner: no roadworthy certificate and no fees. To a person with beneficial entitlement: a roadworthy certificate under 30 days old (unless exempt) and the transfer fee. To another person or company: roadworthy, transfer fee and motor vehicle duty. Temporarily to the authorised representative while the estate is settled: the transfer fee only. Permanently to the authorised representative (if not the spouse or a beneficiary): roadworthy, transfer fee and duty.",
  "Lodge transfers in person or by post. VicRoads doesn't keep or copy your documents, and can't return originals, so post certified copies.",
  "Not keeping the car? Cancel the registration with the 'Cancellation and refund request for deceased estate' form, in person at a Customer Service Centre.",
  "Surrender the driver licence with the same cancellation form, in person. The estate may get a refund by cheque to the authorised representative, made out to the estate, less an administration fee. VicRoads doesn't refund learner permits or vessel registrations.",
  "Custom plates go with the car if you transfer them together. To keep them, remove them before the transfer and use the 'Transfer of registration number rights agreement for deceased estate' form. Boats use a separate vessel transfer form, and a boat trailer is transferred separately as a vehicle."],
 [("What happens to car registration when someone dies in Victoria?","The estate's authorised representative must transfer or cancel it with VicRoads. VicRoads suggests doing all licence, registration and plate matters in one visit to a Customer Service Centre."),
  ("Do I need probate to transfer a car in Victoria?","Not always. VicRoads accepts the relevant section of the will, probate, letters of administration, a solicitor's letter, or for estates worth less than $32,470 a statutory declaration, to establish the authorised representative."),
  ("Is there a fee to transfer a deceased person's car to their spouse in Victoria?","No. VicRoads says a transfer to the spouse or partner needs no roadworthy certificate and no fees."),
  ("Do I need a roadworthy certificate?","For transfers to a person with beneficial entitlement, another person or company, or permanently to the authorised representative, yes: one under 30 days old unless exempt. Not for a spouse or partner, or a temporary transfer to the representative."),
  ("Can I do it online or by post?","Proving you're the authorised representative must be done in person. Notifying the death and lodging transfer forms can be done in person or by post to GPO Box 1644, Melbourne VIC 3001, with certified copies."),
  ("Is there a time limit?","VicRoads' deceased estate transfer form says to return it within 90 days of becoming the authorised representative."),
  ("Can the estate get a refund on the licence or registration?","If you cancel a licence, the estate may be eligible for a refund by cheque, less an administration fee (no refund if it's below the fee). There are no refunds for learner permits or vessel registrations.")],
 [VIC_DE,VIC_TF],
 ["Do it all in one VicRoads visit","Authorised representative proven in person","Spouse/partner: no roadworthy, no fees","Transfer form within 90 days of becoming representative"],
 ["/guides/vehicle-registration-after-death-nsw/","/guides/car-registration-driver-licence-after-death-queensland/","/guides/death-certificate-australia/","/guides/australian-digital-estate-guide/","/guides/what-to-do-when-someone-dies-digital-checklist/"])

WA=("vehicle-licence-after-death-western-australia","Transfer a WA vehicle licence (car registration) after a death",
 "In Western Australia, a deceased person's vehicle licence (registration) is transferred with a Declaration of Deceased Estate (Form E172) at a Department of Transport and Major Infrastructure (DTMI) service centre or regional agent, or by post. It can't be done online. You'll need an original or certified death certificate, the will or letters of administration, current licence papers if available, and proof of identity plus evidence of your authority. A transfer fee always applies; if the car goes to a beneficiary under the will, or an entitled relative where there's no will, only nominal duty is payable.",
 ["Complete the Declaration of Deceased Estate (Form E172), giving the vehicle's details and the person it's going to.",
  "Gather an original or certified copy of the death certificate, an original or certified copy of the will or letters of administration, the current licence papers (if available), and proof of identity that meets DTMI requirements with evidence of your authority to act for the estate.",
  "Check whether you need probate. Transport WA says executors may need to apply to the Supreme Court of WA for a grant of probate, and supply a certified copy, but not always; it recommends independent legal advice.",
  "Multiple executors but only one acting? That person completes a general statutory declaration stating that probate or administration was granted to them alone, or that all executors or administrators agreed they can act alone.",
  "Lodge at a DTMI service centre or regional agent, or post to Driver and Vehicle Services, GPO Box R1290, Perth WA 6844. By post, include certified copies of the will and death certificate; DTMI doesn't return them.",
  "Pay the transfer fee. Duty is nominal if the transferee is a beneficiary of the will for that vehicle or, with no will (or a will that doesn't mention the vehicle), an entitled person under the Administration Act 1903. Otherwise full vehicle licence duty is generally payable.",
  "Optional (personalised) plates: to keep them with the car, the executor or seller completes form VL176 and the new holder pays a transfer fee. Otherwise return them and buy ordinary plates.",
  "Check for unpaid fines first. Unpaid infringement notices or court fines can suspend a vehicle licence or block a transfer.",
  "Driver's licence: Births, Deaths and Marriages WA periodically notifies DTMI, or you can show a certified death certificate at a service centre. The licence record is updated so no more mail is sent, and the next of kin or executor can surrender the licence card at any service centre or regional agent."],
 [("Can I transfer a deceased person's car online in WA?","No. Transport WA says you can't transfer a vehicle licence from a deceased estate online. Use a DTMI service centre, a regional agent or the post."),
  ("What form do I need?","The Declaration of Deceased Estate (Form E172), plus the death certificate, the will or letters of administration, licence papers if available, and proof of identity and authority."),
  ("Is stamp duty payable when inheriting a car in WA?","A transfer fee is always payable. If the car goes to a beneficiary under the will, or to an entitled person where there's no will, only a nominal amount of duty is payable."),
  ("Who is an 'entitled person' if there's no will?","Under the Administration Act 1903: a husband, wife, child, grandchild, parent, grandparent, brother, sister, child of a deceased brother or sister, uncle, aunt, or child of a deceased uncle or aunt. A de facto partner counts as a spouse if they lived together for at least 2 years immediately before the death."),
  ("Do I need probate to transfer a car in WA?","Not always. Transport WA says executors may need a grant of probate, and recommends independent legal advice to check."),
  ("What if the person died overseas?","DTMI accepts an original overseas death certificate. If it isn't entirely in English, it must be translated by a NAATI-certified translator or the Department of Home Affairs Free Translating Service."),
  ("What happens to their WA driver's licence?","Births, Deaths and Marriages WA periodically notifies DTMI, and the record is updated so no correspondence is sent. The next of kin or executor can surrender the licence card at any service centre or regional agent.")],
 [WA_DE,WA_E172,WA_DEC,WA_GOV],
 ["Form E172, not online","Service centre, regional agent or post","Transfer fee always; nominal duty for beneficiaries","Unpaid fines can block the transfer"],
 ["/guides/vehicle-registration-after-death-victoria/","/guides/vehicle-registration-after-death-nsw/","/guides/death-certificate-australia/","/guides/australian-digital-estate-guide/","/guides/what-to-do-when-someone-dies-digital-checklist/"])

SA=("vehicle-registration-after-death-south-australia","Transfer a car registration after a death in South Australia",
 "In South Australia, Births, Deaths and Marriages tells Service SA about a death. A vehicle in joint names then transfers automatically to the surviving owner. Otherwise, the executor signs the registration details certificate completed in the new owner's name, and you take it with the will or other estate documents to a Service SA centre and pay a $33 transfer fee. Beneficiaries may get a full or partial stamp duty exemption with proof of entitlement and an exemption application. If the estate isn't finalised, the car can be registered to 'The Estate of [name]' for up to 12 months.",
 ["If Service SA hasn't been notified yet, bring a death certificate, a newspaper death notice or a letter from a solicitor.",
  "Joint owners: once Service SA knows of the death, the vehicle automatically transfers to the surviving owner.",
  "Otherwise, complete the registration details certificate in the new owner's name, signed by the executor.",
  "Visit a Service SA centre with the will or other estate documents and pay the $33 transfer fee.",
  "Claim any stamp duty exemption at the same time: bring proof of entitlement (for example the will or probate) and a completed Application for exemption from stamp duty (form MR4). RevenueSA says it may also ask for the will and a statement of assets and liabilities or, with no will, letters of administration and an explanation of how you're related.",
  "One beneficiary: a full exemption may be granted if the will confirms entitlement. Several beneficiaries: a partial exemption may apply, and registering the car to one of them needs a signed statement from the others giving up their interest.",
  "Estate not finalised but the car needs registering? The executor or administrator can register it to 'The Estate of [name of deceased]' for up to 12 months.",
  "Selling to someone who isn't a beneficiary: the executor signs the transfer form and no stamp duty exemption applies.",
  "Missed the exemption? RevenueSA accepts an application for a refund of stamp duty with the supporting information and a copy of the certificate of registration."],
 [("What happens to a jointly owned car when one owner dies in SA?","Once Service SA is notified of the death (usually by Births, Deaths and Marriages), the vehicle automatically transfers to the surviving owner. If it hasn't been notified, you can request the transfer with a death certificate, newspaper death notice or solicitor's letter."),
  ("How much does it cost to transfer a deceased person's car in SA?","Service SA lists a $33 transfer fee. Stamp duty may be fully or partly exempt for beneficiaries; a sale to anyone else gets no exemption."),
  ("Do beneficiaries pay stamp duty on an inherited car in SA?","RevenueSA says a stamp duty exemption applies when the executor or administrator transfers a vehicle to a person entitled to it under the will or the rules of intestacy. Claim it with form MR4 when you lodge the transfer."),
  ("Can I register the car while the estate is being settled?","Yes. The executor or administrator can register it in the name of 'The Estate of [name of deceased]' for up to 12 months."),
  ("Do I have to go to a Service SA centre?","Service SA's deceased estate page tells you to visit a Service SA centre with the will or other estate documents and pay the fee."),
  ("What about trailers and caravans?","Service SA says there's no stamp duty for trailers or caravans with a gross trailer mass of 4.5 tonnes or less.")],
 [SA_DE,SA_RV],
 ["Joint names: automatic transfer to the survivor","$33 transfer fee at a Service SA centre","Stamp duty exemption for beneficiaries (form MR4)","'Estate of' registration for up to 12 months"],
 ["/guides/vehicle-registration-after-death-victoria/","/guides/vehicle-licence-after-death-western-australia/","/guides/vehicle-registration-after-death-nsw/","/guides/death-certificate-australia/","/guides/australian-digital-estate-guide/"])

DOM=("au-domain-name-after-death","What happens to a .au domain name when the owner dies?",
 "A .au domain name is a licence, not property you own outright. Under auDA's Licensing Rules (rule 2.11.4), when an individual registrant dies, the executor of their estate becomes responsible for the licence as if they were the registrant, and must within a reasonable time either transfer it or cancel it, having regard to the person's wishes and the executor's legal obligations. The new holder must be eligible (including having an Australian presence), the request goes in writing to the registrar, and the licence must not have expired. A lapsed .au name can be renewed for 30 days after expiry; after that anyone can register it.",
 ["Plan ahead: list each domain in your digital estate plan with the registrar (domain provider), the account login, the renewal date, and who should get it. Keep renewals paid well ahead.",
  "After a death, find the registrar of record. auDA's 'Manage your .au domain name' page links to a .au WHOIS lookup tool for this.",
  "Contact that registrar as the executor. auDA says domain operation issues go to your domain name provider; auDA itself handles rules, policies and complaints.",
  "Decide: transfer or cancel. Rule 2.11.4 requires the executor to do one or the other within a reasonable timeframe, having regard to the registrant's wishes.",
  "For a transfer, check the new holder qualifies. They must have an Australian presence (for example an Australian citizen or permanent resident, or an Australian company or ABN holder) and meet the eligibility rules for that namespace. An id.au name, for example, must belong to a person and match their name.",
  "Make the request in writing to the registrar while the licence is current. The new holder enters a new licence agreement, picks a licence period and pays the licence fee; the registrar must transfer it within two calendar days of the request.",
  "Watch the expiry date. A licence can be renewed from 90 days before expiry and up to 30 days after; if it isn't renewed within those 30 days, the name becomes available to the public on a first come, first served basis. A cancelled licence can't be transferred.",
  "Remember the rest of the site: hosting, email on the domain and website content are separate accounts and need their own instructions. See our WordPress.com and GitHub pages."],
 [("Do you own a .au domain name?","No. auDA's rules define a licence as a non-exclusive, non-transferable, revocable licence to use a domain name; a registrant doesn't legally 'own' the name."),
  ("What happens to my .au domain when I die?","Under auDA rule 2.11.4, your executor becomes responsible for it as if they were the registrant and must transfer or cancel it within a reasonable timeframe, having regard to your wishes."),
  ("Can my family inherit my .au domain?","Yes, if they're eligible. The new holder must have an Australian presence and meet the eligibility criteria for that namespace, and the transfer is requested in writing through the registrar while the licence is current."),
  ("What if the domain expires before we deal with it?","It can still be renewed within 30 calendar days after expiry. After that, auDA's rules say the name becomes available to the public on a first come, first served basis."),
  ("Who do I contact, auDA or the registrar?","The registrar (domain name provider) of record, which you can find through auDA's .au WHOIS lookup. auDA handles rules, policies and complaints; its enquiry line is 1300 732 929 (8am–8pm AEST/AEDT, seven days)."),
  ("Do these rules cover .com domains?","No. auDA's rules apply to .au names. Other endings follow their registrar's terms, so check with that registrar.")],
 [AUDA_LR,AUDA_MG,AUDA_CT],
 ["A .au name is a licence, not property","Executor must transfer or cancel (rule 2.11.4)","New holder needs an Australian presence","30-day renewal window after expiry"],
 ["/platforms/wordpress-com/","/platforms/github/","/platforms/google-gmail/","/guides/digital-estate-checklist/","/guides/australian-digital-estate-guide/"])

NEW_GUIDES=[VIC,WA,SA,DOM]
NEW_PATHS=[f"/guides/{g[0]}/" for g in NEW_GUIDES]
REFRESHED=["/guides/car-registration-driver-licence-after-death-queensland/","/platforms/spotify/"]
SHORT=[("How do I transfer a car registration after a death in Victoria?","The authorised representative goes to a VicRoads Customer Service Centre with the 'Transfer of registration from a deceased estate' form. A spouse or partner pays no fees and needs no roadworthy.","/guides/vehicle-registration-after-death-victoria/"),
("How do I transfer a deceased person's car in WA?","Form E172 with the death certificate, the will or letters of administration and ID, at a DTMI centre, regional agent or by post (not online). Transfer fee; nominal duty for beneficiaries.","/guides/vehicle-licence-after-death-western-australia/"),
("How do I transfer a car registration after a death in SA?","Joint names transfer automatically. Otherwise the executor signs the registration certificate; $33 fee at Service SA; beneficiaries can claim a stamp duty exemption (MR4).","/guides/vehicle-registration-after-death-south-australia/"),
("What happens to a .au domain name when the owner dies?","Under auDA rule 2.11.4 the executor becomes responsible and must transfer it to an eligible person or cancel it. Renew within 30 days of expiry or it's released.","/guides/au-domain-name-after-death/")]

def _add(lst,s):
    if s not in lst: lst.append(s)
def pre(enrich,growth,pack2):
    enrich.GUIDE_NEW.extend(NEW_GUIDES)
    growth.SHORT.extend(SHORT)
    for p in NEW_PATHS+REFRESHED: pack2.LASTMOD[p]=DATE; pack2.REV[p]=CHK
    for p in NEW_PATHS: pack2.PUBLISHED[p]=DATE
    pack2.CHECKED_AT.update(CHECKED_AT)
    for p in enrich.NEWP:
        if p["slug"] in ("wordpress-com","github"): _add(p.setdefault("related",[]),"/guides/au-domain-name-after-death/")
    V,W,S,D="/guides/vehicle-registration-after-death-victoria/","/guides/vehicle-licence-after-death-western-australia/","/guides/vehicle-registration-after-death-south-australia/","/guides/au-domain-name-after-death/"
    links={"car-registration-driver-licence-after-death-queensland":[V,W,S],
      "vehicle-registration-after-death-nsw":[V,W,S],
      "death-certificate-australia":[V,W,S],
      "australian-digital-estate-guide":[V,W,S,D],
      "what-to-do-when-someone-dies-digital-checklist":[V,D],
      "digital-estate-checklist":[D]}
    for i,x in enumerate(enrich.GUIDE_NEW):
        s,t,an,st,f,src,tl,rel=x
        add=[a for a in links.get(s,[]) if a not in rel and a!=f"/guides/{s}/"]
        enrich.GUIDE_NEW[i]=(s,t,an,st,f,src,tl,rel+add)
    growth.EXTRA["australian-digital-estate-guide"]=growth.EXTRA.get("australian-digital-estate-guide","").replace("NSW car rego</a>","NSW car rego</a> · <a href='/guides/vehicle-registration-after-death-victoria/'>Vic car rego</a> · <a href='/guides/vehicle-licence-after-death-western-australia/'>WA car rego</a> · <a href='/guides/vehicle-registration-after-death-south-australia/'>SA car rego</a> · <a href='/guides/au-domain-name-after-death/'>.au domain names</a>",1)
