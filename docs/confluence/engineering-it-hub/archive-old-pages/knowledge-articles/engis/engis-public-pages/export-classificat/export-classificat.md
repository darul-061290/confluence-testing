# Export Classification Explanation

**Original:** [https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337023900/Export+Classification+Explanation](export-classificat.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 903219352 |
| Space | ENGIS |
| Created | 2023-10-25T11:33:30.731-04:00 |
| Created by | Richard Adams |
| Last updated | 2023-10-25T11:43:38.105-04:00 |
| Last updated by | Richard Adams |
| Version | 1 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

Quick description of Export classification/citizenship values in AD contained in extensionAttibute8 in AD:

- 2 = US Person or US Green Card user, full access
- 0 = Non-US, non-Restricted user: no access to itar, access to expctlUS with license only
- 5 or 9 = Restricted user: no access to itar/expctl/expctlus class data

If this is incorrect you will need to reach out to HR and/or go into workday and update your value. ← Link to other page

#### Data classification descrition from ADI Complance:

*Last updated 5/22/2023:*

Outlined below are the differences between technology controlled under the U.S. Export Administration Regulations (EAR), technology controlled under the International Traffic in Arms Regulations (ITAR), technology that is considered to be Controlled Unclassified Information (CUI) and cloud compliance requirements.

1. About 95% of ADI’s technology is EAR99. This is a designation for items subject to the EAR but are not identified on the Commerce Control List (CCL). They are controlled only to embargoed countries. There is no ADI technology code tag.
2. The next largest category is technology controlled for Anti-Terrorism (AT) purposes only which is also only controlled to embargoed countries. They are designated with **Exp\_AT**.
3. Our next category is High Speed Converters (ADCs and DACs) which are controlled to countries in [Country Group D](https://www.bis.doc.gov/index.php/documents/regulation-docs/2255-supplement-no-1-to-part-740-country-groups-1/file) as well as embargoed countries. These technologies are coded **Expctl**. There is no license requirement for friendly countries like Ireland, etc. Only to China, Russia and so on.
4. Our technologies most stringently controlled under the EAR are our MMIC power amplifiers and certain accelerometers. These are designated with **Expctlus**.
5. Finally we have a few products and technologies controlled under the ITAR and they are designated as **Expectl\_ITAR**.

Numbers 1 - 4 are all EAR technologies and should NOT be referred to as ITAR. The below table identifies access restrictions by Citizenship Code to these technology categories. These restrictions must be configured wherever the technology resides.

<span id="us-export-license-required"></span>

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  |  | **US Export License Required?** | | | | |
| **Citizenship** | **ADI Citizenship Code** | **(None)** | **Exp\_AT** | **Expctl** | **Expctlus** | **Expctl\_ITAR** |
| **EAR99** | **3E991, 5E991, etc.** | **( 3E001 – Non- MMIC)** | **(3E001 -MMIC, 7E001)** |
| **No information on employee** | **9** |  | **X** | **X** | **X** | **X** |
| **Embargoed Country** | **8** |  | **X** | **X** | **X** | **X** |
| **Restricted Country** **(Ctry Group D (1,2,3,4)** | **5** |  |  | **X** | **X** | **X** |
| **US Citizen / LPR** | **2** |  |  |  |  |  |
| **Non-US/non-restricted Country** | **0** |  |  | **(TSR)** | **X** | **X** |
| **(Ctry Groups A&B)** |

Both ITAR and EAR export controlled technology can be stored on the cloud subject to certain requirements. Guidance on the EAR and the cloud can be found in the attached document. Guidance on ITAR controlled technologies is as follows:

Sending, taking, or storing ITAR-controlled technical data does not constitute an export (**22 CFR § 120.54(a)**) as long as such data is:

- Unclassified;
- Secured using “end-to-end” encryption;
- Secured using cryptographic modules (hardware or software) compliant with Federal Information Processing Standards Publication 140–2 (FIPS 140–2) or its successors, supplemented by software implementation, cryptographic key management and other procedures and controls that are in accordance with guidance provided in current US National Institute for Standards and Technology (NIST) publications, or by other cryptographic means that provide security strength that is at least comparable to the minimum 128 bits of security strength achieved by the Advanced Encryption Standard (AES-128);
- Not intentionally sent to a person in or stored in a country proscribed in [22 CFR § 126.1](https://www.ecfr.gov/current/title-22/chapter-I/subchapter-M/part-126/section-126.1), *i.e.*, countries subject to US arms embargoes or the Russian Federation (the “Excluded Countries”); and
- Not sent from any Excluded Country.

There are many ITAR compliant cloud services and Microsoft Azure is one of them.

Finally, in 2021, ADI Compliance and Info-Sec undertook an internal assessment of what technology at ADI could be considered CUI. It was determined none of our technologies controlled under the EAR are CUI. These are all Commercial Off the Shelf (COTS) technologies. The only technologies developed or modified for government contracts are those controlled under the ITAR. We presented our findings to PwC who confirmed our analysis was solid for defining the Cyber Maturity Model Certification (CMMC) boundary.
