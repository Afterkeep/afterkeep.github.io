# Content pack 10 (7 Dec 2026, AEST). (File is pack11.py because pack10.py holds the 1 Dec monthly review.)
# Every fact here was checked against the cited official page on 7 Dec 2026 (curl; Chrome-impersonated curl for Coinbase).
# New: ACT, Tasmania and NT car registration after a death; capital gains tax on inherited crypto in Australia (ATO);
# Swyftx platform page (Swyftx support article + Estates request form).
# Skipped again: TikTok, eBay, Airbnb/Uber/Garmin/Shopify, Etsy/Patreon/Signal/Afterpay (see packs 6-9).
# Skipped this run: CoinSpot (no official deceased-estate help page found; only law-firm/blog pages), NT "Buying and selling a
# used vehicle" page (403 to curl), so the NT roadworthy (7+ years) rule isn't used. Tas and NT pages don't describe
# licence cancellation, so the guides don't make licence claims for those places.
# Refreshed: Coinbase page (help article re-read: adds "Affidavit for Collection" to accepted probate documents) and the
# final 'date of death' tax return guide (ATO page re-read, last updated 4 June 2026; adds the CGT/lapsed-losses FAQ and crypto link).
DATE="2026-12-07"; CHK="7 Dec 2026"
ACT_DE=("Access Canberra: Vehicles from deceased estates","https://www.accesscanberra.act.gov.au/driving-transport-and-parking/registration/vehicles-from-deceased-estates")
ACT_TF=("Access Canberra: Application to transfer vehicle registration (PDF)","https://www.accesscanberra.act.gov.au/__data/assets/pdf_file/0006/2231925/Application-to-Transfer-Vehicle-Registration.pdf")
ACT_DX=("Access Canberra: Application for duty exemption for a motor vehicle (PDF)","https://www.accesscanberra.act.gov.au/__data/assets/pdf_file/0011/2239229/Application-for-duty-exemption-for-a-motor-vehicle.pdf")
TAS_TR=("Transport Tasmania: Transfer of registration","https://www.transport.tas.gov.au/registration/buying_selling_or_transferring/transfer_of_registration")
TAS_EX=("Transport Tasmania: Exemption tables for beneficiaries and family law court orders","https://www.transport.tas.gov.au/registration/registration_fees/exemption_tables_for_beneficiaries_and_family_law_court_orders")
TAS_SRO=("State Revenue Office Tasmania: Deceased estate exemptions","https://www.sro.tas.gov.au/motor-vehicle-duty/exemptions/deceased-estate-exemptions")
TAS_APP=("State Revenue Office Tasmania: Apply for a deceased estate exemption","https://www.sro.tas.gov.au/motor-vehicle-duty/exemptions/deceased-estate-exemptions/apply-for-a-deceased-estate-exemption")
NT_EV=("NT.GOV.AU: Evidence of vehicle ownership (incl. deceased estates)","https://nt.gov.au/driving/rego/getting-an-nt-registration/evidence-of-vehicle-ownership")
NT_BUY=("NT.GOV.AU: New owner responsibilities: buyer (R11 transfer)","https://nt.gov.au/driving/rego/existing-nt-registration/buying-selling-a-used-vehicle-registration/buyer-apply-to-transfer-vehicle-ownership")
NT_REG=("NT.GOV.AU: Register or transfer your vehicle","https://nt.gov.au/driving/rego/getting-an-nt-registration/register-or-transfer-your-vehicle")
ATO_INH=("ATO: How CGT applies to inherited assets","https://www.ato.gov.au/individuals-and-families/investments-and-assets/capital-gains-tax/inherited-assets-and-capital-gains-tax/how-cgt-applies-to-inherited-assets")
ATO_CB=("ATO: Cost base of inherited assets","https://www.ato.gov.au/individuals-and-families/investments-and-assets/capital-gains-tax/inherited-assets-and-capital-gains-tax/cost-base-of-inherited-assets")
ATO_CC=("ATO: How to work out and report CGT on crypto","https://www.ato.gov.au/individuals-and-families/investments-and-assets/crypto-asset-investments/how-to-work-out-and-report-cgt-on-crypto")
ATO_REC=("ATO: Keeping crypto records","https://www.ato.gov.au/individuals-and-families/investments-and-assets/crypto-asset-investments/keeping-crypto-records")
ATO_FIN=("ATO: Doing a final tax return for the deceased person","https://www.ato.gov.au/individuals-and-families/deceased-estates/doing-a-final-tax-return-for-the-deceased-person")
SWY=("Swyftx Support: Claiming an inherited account (Deceased estate)","https://support.swyftx.com/en/articles/11739748-claiming-an-inherited-account-deceased-estate")
SWY_F=("Swyftx: Estates request form","https://swyftxforms.formstack.com/forms/deceased_estate")
CB="https://help.coinbase.com/en/coinbase/managing-my-account/other/how-do-i-gain-access-to-a-deceased-family-members-coinbase-account"
CHECKED_AT={u:CHK for _,u in [ACT_DE,ACT_TF,ACT_DX,TAS_TR,TAS_EX,TAS_SRO,TAS_APP,NT_EV,NT_BUY,NT_REG,ATO_INH,ATO_CB,ATO_CC,ATO_REC,ATO_FIN,SWY,SWY_F]}
CHECKED_AT[CB]=CHK
CARS=["/guides/vehicle-registration-after-death-nsw/","/guides/vehicle-registration-after-death-victoria/","/guides/car-registration-driver-licence-after-death-queensland/"]

ACT=("vehicle-registration-after-death-act","Transfer or cancel an ACT car registration after a death",
 "In the ACT, only a beneficiary, executor or administrator can transfer or cancel a deceased person's vehicle registration, in person at an Access Canberra Service Centre. Access Canberra says these transactions are free and exempt from motor vehicle duty (a pro rata catch-up fee applies only if the deceased had a registration concession the new operator doesn't). Bring your ACT driver licence or full proof of identity, the original or certified death certificate, the will (if there is one), the 'Application to transfer vehicle registration' form and the 'Application for duty exemption for a motor vehicle' form.",
 ["Work out who can act. Access Canberra only accepts a transfer or cancellation request from a beneficiary, executor or administrator of the estate.",
  "Jointly registered car: if two people are registered operators and one has died, the registration can go to the other person. They visit a Service Centre with their ACT driver licence or full proof of identity, the original or certified copy of the death certificate (overseas certificates included), and both forms. Renewal notices stop if the primary operator is recorded as deceased, until the transfer is done.",
  "Car left in a will: bring your ACT licence or full proof of identity, the original or certified copy of the death certificate and of the will, plus both forms. If the will names several beneficiaries, add a letter from all the other beneficiaries saying you can have the vehicle; if it names several executors, add a letter from the other executors.",
  "No will: the next of kin or administrator brings ID, the death certificate, both forms, and either letters of administration from the Supreme Court or Access Canberra's statutory declaration, which must include the wording Access Canberra sets out (that no will is known and you're entitled as next of kin). Access Canberra may still ask for letters of administration or probate if your entitlement isn't clear.",
  "Public Trustee is administrator: the beneficiary brings ID, a letter on Public Trustee letterhead saying who the vehicle goes to, and both forms.",
  "Inspections: none is needed for a vehicle currently registered in the ACT (or unregistered for less than 12 months), and no vehicle identity inspection unless it's a written-off vehicle or an authorised examiner directs it.",
  "Not keeping the car? Cancel as part of the same process: bring ID, the death certificate and the will, surrender the number plates (or a statutory declaration if they're lost, stolen or destroyed) and complete the 'Application to cancel vehicle registration' form. You may get a pro-rata refund of the registration and Motor Accident Injuries (MAI) insurance fees.",
  "Selling it? Access Canberra suggests transferring it into the beneficiary's name first. If it's sold in the deceased's name, the buyer needs proof of purchase, the death certificate and the will, and pays the usual transfer fees and duty."],
 [("What happens to car registration when someone dies in the ACT?","It must be transferred to someone else or cancelled. Only a beneficiary, executor or administrator can ask Access Canberra to do this, in person at a Service Centre."),
  ("Is there a fee to transfer a deceased person's car in the ACT?","No. Access Canberra says these transactions are free and exempt from motor vehicle duty. A pro rata catch-up fee applies only if the deceased had a registration concession that the new operator doesn't have."),
  ("Do I need probate to transfer a car in the ACT?","Not always. With a will, Access Canberra asks for the original or certified will and death certificate. With no will, next of kin can use a statutory declaration instead of letters of administration, though Access Canberra may ask for a grant if entitlement isn't clear."),
  ("Does the car need an inspection?","Not if it's currently ACT-registered or has been unregistered for less than 12 months, and not a vehicle identity inspection unless it's a written-off vehicle or an examiner directs it."),
  ("Can I do it online?","No. Access Canberra's deceased estates page asks applicants to visit an Access Canberra Service Centre, and the transfer form says it must be submitted in person."),
  ("Can the estate get a refund if we cancel the registration?","Possibly. Access Canberra says you may receive a pro-rata refund of the registration and MAI insurance fees when you cancel and surrender the plates.")],
 [ACT_DE,ACT_TF,ACT_DX],
 ["Free and duty-exempt","Beneficiary, executor or administrator only","In person at a Service Centre","Pro-rata refund if cancelled"],
 CARS+["/guides/death-certificate-australia/","/guides/australian-digital-estate-guide/"])

TAS=("vehicle-registration-after-death-tasmania","Transfer a Tasmanian car registration after a death",
 "In Tasmania you transfer a deceased person's vehicle registration at Service Tasmania with the usual transfer documents (the MR1 on the back of the registration certificate or form MR116), plus a State Revenue Office statutory declaration if you're claiming the deceased estate duty exemption. A beneficiary under the will who was a joint registered operator and owner pays no transfer fee and no duty; other beneficiaries pay the transfer fee but are exempt from duty. The executor can claim the exemption even before probate is granted. If no beneficiary takes the vehicle, the Registrar can suspend or cancel the registration.",
 ["Check how the car was registered. If it was owned and registered jointly, the surviving owner(s) sign the transfer application with the SRO's 'Motor vehicle transfer to joint owners exemption' statutory declaration; the estate doesn't need an official personal representative for this.",
  "Not jointly registered, and there's a will: the executor named in the will signs the transfer application into the beneficiary's name, with the SRO's executor statutory declaration and a copy of the last known will. The SRO says this exemption can apply even where probate hasn't been granted.",
  "Not jointly registered, with a personal representative: someone holding probate (with the will), letters of administration, or a Public Trustee certificate of administration or election signs the transfer to the beneficiary under the will or the person entitled under the Intestacy Act 2010, with the personal representative statutory declaration.",
  "Go to Service Tasmania with a Tasmanian driver licence or evidence of identity, the transfer application (MR1 on the back of the registration certificate, or MR116) and the duty exemption declaration. Service Tasmania staff check the declaration and tell you whether you qualify.",
  "Fees: Transport Tasmania's table says a beneficiary under the will who was a joint registered operator and owner is exempt from both the transfer fee and duty; a beneficiary who wasn't a joint operator pays the transfer fee but is exempt from duty.",
  "No exemption, or a sale to someone outside the estate? Transport Tasmania says you need the documents for a general transfer, and the usual transfer fee and duty apply. General transfers must be done within 14 days of acquiring the vehicle.",
  "If no beneficiary wants the vehicle, Transport Tasmania says the Registrar of Motor Vehicles may suspend or cancel the registration."],
 [("What happens to car registration when someone dies in Tasmania?","It's transferred to the surviving joint owner or the beneficiary at Service Tasmania. If no beneficiary takes responsibility, the Registrar of Motor Vehicles may suspend or cancel it."),
  ("Do beneficiaries pay stamp duty on an inherited car in Tasmania?","No, if they qualify. The Duties Act 2001 lets a vehicle be transferred to a beneficiary of a deceased estate without duty; you lodge the State Revenue Office statutory declaration with the transfer."),
  ("Is there a transfer fee?","It depends. A will beneficiary who was a joint registered operator and owner with the deceased pays no transfer fee; a beneficiary who wasn't a joint operator pays the transfer fee (but not duty)."),
  ("Do I need probate to transfer a car in Tasmania?","Not necessarily. The SRO says the executor named in the will can claim the exemption on a transfer to the beneficiary even where probate hasn't been granted, with a copy of the will and the executor statutory declaration."),
  ("What if the car was in joint names?","The surviving owner(s) sign the transfer with the joint-owners exemption statutory declaration. You don't need to prove the death if the Motor Registry already has it recorded; Service Tasmania can check."),
  ("Where do I send an SRO exemption application?","The SRO accepts applications by email to dutyhelp@treasury.tas.gov.au or by mail to State Revenue Office, GPO Box 1374, Hobart Tas 7001. For a vehicle transfer, Service Tasmania staff check the declaration at the counter.")],
 [TAS_TR,TAS_EX,TAS_SRO,TAS_APP],
 ["Duty exemption for estate beneficiaries","Joint operator beneficiary: no transfer fee","Executor can claim before probate","Transfer at Service Tasmania"],
 CARS+["/guides/death-certificate-australia/","/guides/australian-digital-estate-guide/"])

NT=("vehicle-registration-after-death-northern-territory","Transfer a Northern Territory car registration after a death",
 "In the NT, a surviving joint owner can transfer the registration into their name by giving the Motor Vehicle Registry (MVR) an original or certified death certificate. Otherwise, the executor, administrator or beneficiary transfers it with the R11 form and evidence of authority: with a will, a copy of the will, the death certificate, a letter from the executor (if you're the beneficiary) and a grant of probate if the vehicle is worth $20,000 or more. Without a will, the death certificate plus letters of administration (if $20,000 or more), a letter from the Public Trustee, or a letter from the administrator. Stamp duty exemption can be claimed with the exemption application form.",
 ["Joint names: the surviving owner can automatically transfer the registration into their name by supplying an original or certified copy of the death certificate to MVR.",
  "There's a will: provide a copy of the will, an original or certified copy of the death certificate, a letter from the executor if you're the beneficiary, and a grant of probate if the vehicle's independent value is $20,000 or more.",
  "No will: provide an original or certified copy of the death certificate and one of: formal letters of administration (if the vehicle is worth $20,000 or more), a letter from the Public Trustee, or a letter from the administrator if you're not the administrator.",
  "A beneficiary who doesn't want the car must give a signed letter of authority to transfer or sell it; the same applies if it's sold to a third party.",
  "Fill in the R11 form (apply to register a vehicle or transfer an NT registered vehicle) and attach evidence of your identity and NT residency plus the ownership evidence above. MVR may ask for more documents.",
  "Claim the stamp duty exemption: the executor, administrator or beneficiary can claim it by submitting the NT application for stamp duty exemption with the transfer.",
  "Lodge it at an MVR office, by email to mvr@nt.gov.au (MVR contacts you about payment) or by mail to Motor Vehicle Registry, GPO Box 530, Darwin NT 0801. MVR's transfer page says a transfer of ownership fee applies; the deceased estates guidance doesn't say it's waived.",
  "Selling to someone outside the estate: the executor or administrator first gives MVR the documents above to confirm authority to sell, then lodges a notice of disposal or gives the buyer evidence of ownership."],
 [("What happens to car registration when someone dies in the NT?","A surviving joint owner can transfer it into their name with the death certificate. Otherwise the executor, administrator or beneficiary transfers it through the Motor Vehicle Registry with an R11 form and proof of authority."),
  ("Do I need probate to transfer a car in the NT?","Only if the vehicle's independent value is $20,000 or more. Below that, with a will, MVR asks for a copy of the will, the death certificate and (for a beneficiary) a letter from the executor."),
  ("What if there's no will?","Give MVR the death certificate and letters of administration (if the vehicle is worth $20,000 or more), a letter from the Public Trustee, or a letter from the administrator."),
  ("Is stamp duty payable on an inherited car in the NT?","An exemption can be claimed by the executor, administrator or beneficiary for a vehicle passing under a deceased estate. Submit the NT stamp duty exemption application with the transfer."),
  ("Can I do it by email?","Yes. MVR accepts the completed R11 form and documents by email to mvr@nt.gov.au and then contacts you about payment, as well as in person or by mail."),
  ("Who do I ask about deceased estates in the NT?","NT.GOV.AU says to contact the Public Trustee for deceased estate enquiries, and MVR (mvr@nt.gov.au, 1300 654 628, 8am to 4pm weekdays) for general registration questions.")],
 [NT_EV,NT_BUY,NT_REG],
 ["Joint owner: death certificate only","Probate only if car worth $20,000+","Stamp duty exemption available","Lodge in person, by email or by mail"],
 CARS+["/guides/death-certificate-australia/","/guides/australian-digital-estate-guide/"])

CRYPTO=("crypto-tax-deceased-estate-australia","Inherited crypto and capital gains tax in Australia",
 "Under the ATO's rules, crypto passing to a beneficiary under a will or intestacy generally doesn't trigger capital gains tax: the executor disregards the gain or loss, and the beneficiary takes over the deceased's cost base (for crypto bought on or after 20 September 1985, which covers all crypto). Tax arises later, when the beneficiary sells, swaps, gifts or spends it, and they can count the deceased's holding period towards the 12-month CGT discount. Exceptions: if crypto passes to a foreign resident, a charity or a super fund, CGT applies at death in the 'date of death' return. Sales or swaps the executor makes while winding up the estate are taxed under normal rules. So the transaction history matters as much as the keys.",
 ["Find the records first. The ATO says crypto holders should keep receipts, dates, the purpose and other party (a wallet address is enough), exchange records, the Australian dollar value at each transaction, and digital wallet records and keys. Export exchange histories before any account is closed.",
  "Work out each holding's cost base. For assets the deceased acquired on or after 20 September 1985, the beneficiary's first cost base element is generally the deceased's cost base on the day they died. The ATO treats each crypto asset as a separate CGT asset.",
  "Transfer to beneficiaries: if the crypto passes under the will, intestacy, as a distribution in place of money, or under a qualifying deed of arrangement, the executor (legal personal representative) disregards any gain or loss and there's generally no CGT for the beneficiary at that point.",
  "Watch the exceptions: if crypto passes to a foreign resident beneficiary (where the deceased was an Australian resident and the asset isn't taxable Australian property for them), or to a charity or complying super fund, the gain or loss is worked out using market value at death and reported in the deceased's date of death return.",
  "Report any disposals the deceased made before death (sales, swaps, conversions, spending crypto) in the date of death tax return. Any net capital losses the deceased hadn't used lapse; they don't pass to the estate or beneficiaries.",
  "If the executor sells or swaps crypto while winding up the estate, the ATO says normal CGT rules apply to the executor's capital gain or loss.",
  "When the beneficiary later disposes of it, the normal rules apply. They can treat the crypto as owned since the deceased acquired it when checking the 12-month discount. The ATO's CGT calculator can't be used for inherited assets, so the gain has to be worked out manually (or by an adviser).",
  "Keep records for 5 years from the later of when they're prepared, when the transactions are complete, or the year the CGT event happens."],
 [("Do you pay capital gains tax on inherited crypto in Australia?","Not when you inherit it, generally. The ATO says there are generally no CGT implications when an asset passes to a beneficiary under a will or intestacy. CGT may apply when you later sell, swap, gift or spend the crypto."),
  ("What is the cost base of inherited crypto?","Generally the deceased's own cost base on the day they died, because they acquired it after 20 September 1985. Market value at death is used only in specific cases, such as pre-1985 assets, which doesn't apply to crypto."),
  ("Does the 12-month CGT discount reset when I inherit crypto?","No. For the discount, the ATO lets you treat an inherited asset as owned since the deceased acquired it (if they acquired it on or after 20 September 1985)."),
  ("Can I use the deceased's unused capital losses?","No. The ATO says unapplied net capital losses don't transfer to a beneficiary or the legal personal representative, and losses that can't be used in the date of death return lapse."),
  ("When does CGT apply at the date of death?","When the crypto passes to a foreign resident beneficiary (in the circumstances the ATO lists), a charity or tax-exempt entity, or a complying super fund. The gain is worked out at market value at death and reported in the date of death tax return."),
  ("What if the executor sells the crypto before distributing it?","Then the executor makes the disposal and normal CGT rules apply to that capital gain or loss. Swapping one crypto for another is also a CGT event.")],
 [ATO_INH,ATO_CB,ATO_CC,ATO_REC,ATO_FIN],
 ["Inheriting: generally no CGT","Beneficiary takes deceased's cost base","Holding period carries over for discount","Foreign resident / charity / super fund: CGT at death"],
 ["/guides/final-tax-return-deceased-person-australia/","/best/best-crypto-inheritance-tools/","/platforms/coinbase/","/platforms/swyftx/","/guides/australian-digital-estate-guide/"])

SWYFTX=dict(slug="swyftx",name="Swyftx",cat="crypto",url=SWY[1],
 answer="Swyftx, an Australian crypto exchange, returns a deceased customer's assets only to an authorised person: a solicitor, executor, next of kin or beneficiary deemed by a court or by Swyftx to be responsible for the estate. Anyone can report the death, but the claim goes through Swyftx's online Estates request form with 100 points of certified ID for the claimant, documents such as a certified death certificate and will (and in some cases probate, letters of administration or a power of attorney), and the account holder's full name, date of birth and mobile number. Swyftx follows up by email.",
 steps=["List any Swyftx account in your digital estate plan: the email and mobile number on it, and roughly what it holds. Swyftx needs the account holder's full name, date of birth and mobile number to find the account.",
  "After a death, anyone can tell Swyftx that the account holder has died, but account information goes only to authorised individuals.",
  "Gather 100 points of identification for the person claiming, as certified copies (for example a driver's licence, passport, birth certificate, Australian visa or government photo ID). If the claimant has a verified Swyftx account, Swyftx may use its own verification instead.",
  "Gather documents about the death: a certified copy of the death certificate and of the will, and in some cases a power of attorney, grant of probate or letters of administration. Swyftx says to submit as much as you can if you don't have everything.",
  "Complete the Swyftx Estates request form. It walks through the process step by step and lets you save and resume.",
  "Swyftx contacts you by email if it needs anything else. For help, use the live chat or email estates@swyftx.com.",
  "Ask for a transaction history and a statement of balances at the date of death: in Australia the beneficiary generally takes over the deceased's cost base for capital gains tax."],
 facts=["Claim via the online Estates request form","Contact: estates@swyftx.com or live chat","100 points of certified ID for the claimant","No beneficiary nomination setting described"],
 need=["100 points of certified ID for the claimant","Certified copy of the death certificate","Certified copy of the will","In some cases: power of attorney, grant of probate or letters of administration","Account holder's full name, date of birth and mobile number"],
 timeline="Swyftx publishes no processing time; it says it will contact you by email if anything else is needed.",
 lost=["Crypto moved off Swyftx into a self-custody wallet: Swyftx can't return it, and nobody can move it without the wallet's keys or seed phrase"],
 faqs=[("What happens to my Swyftx account when I die?","Your executor, next of kin, solicitor or beneficiary can claim it through Swyftx's Estates request form. Swyftx only gives account information to people it or a court deems responsible for the estate."),
  ("What documents does Swyftx need for a deceased estate?","100 points of certified ID for the claimant, a certified death certificate and will, and in some cases a power of attorney, probate or letters of administration, plus the account holder's full name, date of birth and mobile number."),
  ("Do I need probate to claim a Swyftx account?","Only in some cases, according to Swyftx. It asks for a grant of probate or letters of administration 'in some cases' and says to submit as much documentation as you can."),
  ("How do I contact Swyftx about a deceased account?","Use the Estates request form linked from Swyftx's support article, the live chat, or email estates@swyftx.com."),
  ("Do I pay tax when I inherit crypto from Swyftx?","Generally not when it passes to you; tax can apply when you later sell or swap it. See our guide to inherited crypto and capital gains tax in Australia.")],
 sources=[SWY,SWY_F,ATO_INH],related=["/platforms/coinbase/","/guides/crypto-tax-deceased-estate-australia/","/best/best-crypto-inheritance-tools/","/guides/australian-digital-estate-guide/"])

TAX_FAQ=("Does a date of death return include capital gains, and what happens to unused losses?","It includes capital gains and losses from CGT events before the death, and any CGT triggered at death when an asset passes to a foreign resident, charity or super fund. The deceased's tax and capital losses can't be carried forward to the estate; any not used in this return lapse.")
NEW_GUIDES=[ACT,TAS,NT,CRYPTO]
NEW_PLAT=[SWYFTX]
NEW_PATHS=[f"/guides/{g[0]}/" for g in NEW_GUIDES]+["/platforms/swyftx/"]
REFRESHED=["/platforms/coinbase/","/guides/final-tax-return-deceased-person-australia/"]
SHORT=[("How do I transfer a car registration after a death in the ACT?","A beneficiary, executor or administrator goes to an Access Canberra Service Centre with ID, the death certificate, the will and two forms. It's free and duty-exempt.","/guides/vehicle-registration-after-death-act/"),
("How do I transfer a deceased person's car in Tasmania?","At Service Tasmania with the transfer form and an SRO statutory declaration. Beneficiaries are exempt from duty; a beneficiary who was a joint operator also pays no transfer fee.","/guides/vehicle-registration-after-death-tasmania/"),
("How do I transfer a deceased person's car in the NT?","Joint owner: give MVR the death certificate. Otherwise lodge an R11 with the will or Public Trustee/administrator letter; probate only if the car is worth $20,000+.","/guides/vehicle-registration-after-death-northern-territory/"),
("Do you pay capital gains tax on inherited crypto in Australia?","Generally not on inheriting. The beneficiary takes the deceased's cost base and pays CGT when they later sell or swap; the holding period carries over for the discount.","/guides/crypto-tax-deceased-estate-australia/"),
("What happens to a Swyftx account when someone dies?","An executor, next of kin, solicitor or beneficiary claims it via Swyftx's Estates request form with certified ID, death certificate and will; contact estates@swyftx.com.","/platforms/swyftx/")]

def _add(lst,s):
    if s not in lst: lst.append(s)
def pre(enrich,growth,pack2):
    enrich.NEWP.extend(NEW_PLAT)
    enrich.GUIDE_NEW.extend(NEW_GUIDES)
    growth.SHORT.extend(SHORT)
    for p in NEW_PATHS+REFRESHED: pack2.LASTMOD[p]=DATE; pack2.REV[p]=CHK
    for p in NEW_PATHS: pack2.PUBLISHED[p]=DATE
    pack2.CHECKED_AT.update(CHECKED_AT)
    cb=enrich.P["coinbase"]
    cb["need"]=[("Probate, Letters Testamentary, Letters of Administration, Affidavit for Collection, or Small Estate Affidavit" if n.startswith("Probate, Letters") else n) for n in cb["need"]]
    for r in ["/platforms/swyftx/","/guides/crypto-tax-deceased-estate-australia/"]: _add(cb.setdefault("related",[]),r)
    A,T,N,C="/guides/vehicle-registration-after-death-act/","/guides/vehicle-registration-after-death-tasmania/","/guides/vehicle-registration-after-death-northern-territory/","/guides/crypto-tax-deceased-estate-australia/"
    links={"car-registration-driver-licence-after-death-queensland":[A,T,N],
      "vehicle-registration-after-death-nsw":[A,T,N],
      "vehicle-registration-after-death-victoria":[A,T,N],
      "vehicle-licence-after-death-western-australia":[A,T,N],
      "vehicle-registration-after-death-south-australia":[A,T,N],
      "death-certificate-australia":[A,T,N],
      "australian-digital-estate-guide":[A,T,N,C,"/platforms/swyftx/"],
      "final-tax-return-deceased-person-australia":[C],
      "shares-after-death-australia":[C],
      "what-to-do-when-someone-dies-digital-checklist":[C]}
    for i,x in enumerate(enrich.GUIDE_NEW):
        s,t,an,st,f,src,tl,rel=x
        add=[a for a in links.get(s,[]) if a not in rel and a!=f"/guides/{s}/"]
        if s=="final-tax-return-deceased-person-australia" and TAX_FAQ not in f:
            # guide pages show 6 FAQs: drop the period FAQ (already in the lead) and merge the losses FAQ into the CGT one
            f=[x for x in f if not x[0].startswith(("What period","Can the deceased person's tax losses"))]+[TAX_FAQ]
        enrich.GUIDE_NEW[i]=(s,t,an,st,f,src,tl,rel+add)
    growth.EXTRA["australian-digital-estate-guide"]=growth.EXTRA.get("australian-digital-estate-guide","").replace("SA car rego</a>","SA car rego</a> · <a href='/guides/vehicle-registration-after-death-act/'>ACT car rego</a> · <a href='/guides/vehicle-registration-after-death-tasmania/'>Tas car rego</a> · <a href='/guides/vehicle-registration-after-death-northern-territory/'>NT car rego</a> · <a href='/guides/crypto-tax-deceased-estate-australia/'>inherited crypto tax</a>",1)
