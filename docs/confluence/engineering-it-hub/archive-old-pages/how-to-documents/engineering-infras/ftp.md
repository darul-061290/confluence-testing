# FTP

<span id="propdata"></span>

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109845225/FTP</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109845225</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2024-05-08T12:23:53.137Z</td></tr><tr><th>Created by</th><td>Poornauday Gurijala</td></tr><tr><th>Last updated</th><td>2026-05-30T13:07:04.495Z</td></tr><tr><th>Last updated by</th><td>Nivaldo Junior</td></tr><tr><th>Version</th><td>5</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>none, user, faq-article, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

FTP

# What are the prerequisites for transferring information outside of ADI.

There are two prerequisites for transferring information outside of ADI.

- You must have an internet access account. The form to request this account is available through the  [ADI employee portal](https://thecircuit.web.analog.com/Pages/CircuitHome.aspx)  in the IS form section. (This process is managed by Corporate IS, it can take upto 2 weeks to get an account activated)

- Proprietary data can only be transferred after it has been encrypted using PGP. The latest documentation on the PGP commands can be found via the [Software Available](https://confluence.analog.com/cad/software/sw_new.html) pages.

# How can I ftp across different machines and to different ADI sites?

To invoke ftp, you execute the command ftp at your user prompt.

During an ftp session the prompt will be as follows.

unix%>ftp

ftp>

To make a connection to a remote host you will enter.

ftp>open <hostname>

If the connection is successful, the remote system prompts for a username and password.

Commands for file transfer are as follows:

ftp>get <remotefilename> <localfilename>

ftp> put <filename>

To exit type quit at the ftp prompt.

ftp>quit

Caution should be taken when [ftp'ing proprietary data.](#propdata)

# How do I exchange data with other ADI employees?

Use the following ADI internal anonymous ftp servers to exchange proprietary data with other Analog employees. You can place data for other employees in the /pub directory on either your site's anonymous ftp server or the anonymous ftp server at the recipient's site. A list of groups/location sand their respective anonymous ftp server names follows:

<span id="group-location"></span><span id="anonymous-ftp-server"></span>

<table class="wrapped"><tbody><tr><th>Group/Location</th><th>Anonymous FTP Server</th></tr><tr><td>ADBVDESIGN, Limerick</td><td>ftp.adbvdesign.analog.com</td></tr><tr><td>ADSC, Santa Clara</td><td>ftp.adsc.analog.com</td></tr><tr><td>CLD, Greensboro</td><td>ftp.cld.analog.com</td></tr><tr><td>CPD, Norwood</td><td>ftp.spd.analog.com</td></tr><tr><td>RSTC, Wilmington</td><td>ftp.adsdesign.analog.com</td></tr><tr><td>ADSENG, Wilmington</td><td>ftp.adsdesign.analog.com</td></tr><tr><td>NWLABS, Oregon</td><td>ftp.adsdesign.analog.com</td></tr><tr><td>NJDESIGN, New Jersey</td><td>ftp.adsdesign.analog.com</td></tr><tr><td>ADSTEST, Wilmington</td><td>Does not have an anonymous FTP server.</td></tr><tr><td>ADSCAMB, Cambridgre</td><td>ftp.adscamb.analog.com</td></tr></tbody></table>

The example below is how to log in and transfer data to ADBVDESIGN.

unix%> ftp ftp.adbvdesign.analog.com

Connected to [ftp.adbvdesign.analog.com](http://ftp.adbvdesign.analog.com). 220 dsun1 FTP server (SunOS 4.1) ready. Name ([ftp.adbvdesign.analog.com](http://ftp.adbvdesign.analog.com):): anonymous 331 Guest login ok, send ident as password. Password: <Type your email address inhere> ftp>cd /pub ftp>bin ftp>put <filename> Proprietary data that has not been encrypted should not be placed on [ftp.analog.com](http://ftp.analog.com), because this ftp server is wide-open to the whole world and anyone with internet access would be able to take this data.

# How can I transfer data outside of ADI via FTP?

As of January 2006, the only method to transfer data outside of ADI is via theft p command. This FAQ page should provide you with all the information you require. However, if you require specific information on ftp it can be found using the unix man pages.

```
man ftp
```

# How can I transfer proprietary data in accordance with ADI's data security policy?

Proprietary data can only be transferred after it has been encrypted using PGP. The latest documentation on the PGP commands can be found via the software available pages.

To put data on Analog's external ftp server (ftp.analog.com) you must meet the prerequisites outlined at the beginning of this document.

Once you have an internet access account, you should follow these [instructions](http://cad.analog.com/faq/ftp_faq.html#Q4) to access the ftp server.

For extra security the external ftp server has a restricted access that specific customers can have access to. It takes several days to make it available to ADI approved customers. The approval will be made on an individual basis. It is highly recommended for customers/contractorswe deal with regularly.

# How can CUSTOMERS transfer/ftp data to ADI? How can I put data on our FTP server for Customers or Vendors?

To put data on Analog's external ftp, serve (ftp.analog.com) you must meet the prerequisite outlined at the beginning of this document. Then follow the instructions below:

Customers/Vendors or anybody external to the ADI network can put data on the Analog ftp server by using anonymous ftp and following the instructions below.

unix%> ftp ftp.analog.com ftp>user anonymous Password: <Type your email address in here> ftp>cd /pub/adi-input+/Tn-gH74Q ftp>bin ftp>put <filename>

The user will not be able to see the directory Tn-gH74Q, but they will be able to change into it. Tell the recipient where the data is and you're all set.

For extra security of the data there is a restricted access ftp server that specific customers can have access to. This ftp server is NOT known by any name and will only accept connections from internet numbers we know and trust. It takes several days to make it available to ADI approved customers. The approvalwill be made on an individual basis. It is highly recommended for customers/contractors we deal with regularly.

To put data on the restricted ftp server you should. :-

ftp 137.71.23.71   
ftp>user anonymous   
Password: <Type your email address in here>   
ftp>cd /pub   
ftp>bin   
ftp>put <filename>

<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1178234"></span>

<table class="relative-table wrapped" style="width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p></p></div></td></tr><tr><th><div class="content-wrapper"><p>Author</p></div></th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><h3>On this page</h3><h3><ul><li><a href="#what-are-the-prerequisites-for-transferring-information-outside-of-adi">What are the prerequisites for transferring information outside of ADI.</a></li><li><a href="#how-can-i-ftp-across-different-machines-and-to-different-adi-sites">How can I ftp across different machines and to different ADI sites?</a></li><li><a href="#how-do-i-exchange-data-with-other-adi-employees">How do I exchange data with other ADI employees?</a></li><li><a href="#how-can-i-transfer-data-outside-of-adi-via-ftp">How can I transfer data outside of ADI via FTP?</a></li><li><a href="#how-can-i-transfer-proprietary-data-in-accordance-with-adis-data-security-policy">How can I transfer proprietary data in accordance with ADI's data security policy?</a></li><li><a href="#how-can-customers-transferftp-data-to-adi-how-can-i-put-data-on-our-ftp-server-for-customers-or-vendors">How can CUSTOMERS transfer/ftp data to ADI? How can I put data on our FTP server for Customers or Vendors?</a></li></ul></h3><p class="auto-cursor-target"><br/></p><h3>Related articles</h3><p></p><p></p><p><em>[contentbylabel macro removed in this copy — resolves against the new space]</em></p><p></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
