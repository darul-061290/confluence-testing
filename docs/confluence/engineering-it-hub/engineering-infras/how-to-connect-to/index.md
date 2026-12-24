# How to connect to and manage your VDI – Updated

## Overview

A VDI (Virtual Desktop Infrastructure) machine is your personal Linux desktop, hosted in the data center. This article explains how to connect to your VDI and how to manage it.

## VDI Details

<span id="host-name-format"></span><span id="username-lx01-domain-analog-com"></span>

<table ac:local-id="8cfe5560952b" data-layout="default"><tbody><tr ac:local-id="c0711ae2a16f"><th ac:local-id="8ea9570d529b"><p local-id="35f46cbbb939"><strong>Host name format</strong></p></th><td ac:local-id="8973ef3c85ad"><p local-id="d43bd07f5345"><code>&lt;username&gt;-lx01.&lt;domain&gt;.analog.com</code></p></td></tr><tr ac:local-id="e08ac48859bb"><th ac:local-id="02861abb783c"><p local-id="c4df1d080b14"><strong>Example</strong></p></th><td ac:local-id="61854ec4904b"><p local-id="d628e2bc9287"><code>juser-lx01.adsdesign.analog.com</code></p></td></tr><tr ac:local-id="f6c8031da2a9"><th ac:local-id="ba5cf8a00575"><p local-id="894a0ab65c42"><strong>Base configuration</strong></p></th><td ac:local-id="9717e393d7b1"><p local-id="46214ce04744">16 GB memory, 6 CPUs</p></td></tr><tr ac:local-id="df84bc733e49"><th ac:local-id="f4fb4e026b89"><p local-id="3fc4b728e995"><strong>Supported connection tools</strong></p></th><td ac:local-id="7f7f4c859251"><p local-id="bd859d3adc2e">ETX (Exceed TurboX), VNC, and PuTTY (command line only)</p></td></tr></tbody></table>

## Connecting to Your VDI

### Option 1: ETX (Exceed TurboX)

1. Follow the [ETX Quick Start Guide](etx-quick-start-gu.md).
2. For FAQs and troubleshooting, see the [RHEL 8 FAQs and Troubleshooting Guide](rhel-8-faqs-and-tr.md).

### Option 2: VNC

1. If VNC Viewer is not installed, request it from [GetITServices](https://getit.corpnt.analog.com/).
2. Launch VNC Viewer on your PC or laptop.
3. Connect to the following address and sign in with your Linux credentials:

   ```
   <hostname>-lx01.<domain>.analog.com:5999
   ```
4. For more detail, see the [VNC6 User Documentation](../infrastructure-faq/vnc6-user-document.md).

### Option 3: PuTTY

For command-line access, see the [PuTTY](../../archive-old-pages/how-to-documents/engineering-infras/putty.md) article.

## Managing Your VDI

To reboot or reconfigure your VDI, use [AutoVM](https://autovm.eng.analog.com) or [CSSP](https://cssp.web.analog.com/).

## FAQ

<details class="confluence-expand"><summary>Who do I contact if I have issues or questions with my VDI?</summary><p local-id="95a4434cb761">Request help through <a href="https://getit.corpnt.analog.com/sc/catalog.product.aspx?product_id=new_service_request">ServiceNow (SNow)</a>, or raise an <a href="https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&amp;category_id=Tools&amp;product_id=IT%5FSupport%5FTicket">IT Support Ticket</a> with Engineering IT.</p></details>

<details class="confluence-expand"><summary>Where is my home directory?</summary><p local-id="6d5cc35381d2">Run the following command on the command line to find out:</p><pre><code>df ~</code></pre></details>

<span id="audience"></span><span id="user"></span>

<table ac:local-id="e053649c42e8" data-layout="default"><tbody><tr ac:local-id="6fa23d27a5f7"><th ac:local-id="594335fb531c"><p local-id="11d7531f48be"><strong>Audience</strong></p></th><td ac:local-id="55f433041b5e"><p local-id="53b4709c6e23">User</p></td></tr><tr ac:local-id="0f7c7ed7dced"><th ac:local-id="5b5b7cd46a0c"><p local-id="ad035b84fd8a"><strong>Document Type</strong></p></th><td ac:local-id="ba34ca1a9049"><p local-id="c75b59dcac38">Informational article</p></td></tr><tr ac:local-id="48c1d14350af"><th ac:local-id="3a0e67180021"><p local-id="bfc7b90542a3"><strong>Related tool or process</strong></p></th><td ac:local-id="f04b008a3659"><p local-id="b143896ae65a">VDI, ETX, VNC</p></td></tr><tr ac:local-id="f2822bc4b611"><th ac:local-id="b3ee72bd99e7"><p local-id="04b31d3c6b16"><strong>Author</strong></p></th><td ac:local-id="288bafcee27f"><p local-id="bf83523ab2c5">Praveen Futado</p></td></tr><tr ac:local-id="68bd70aef024"><th ac:local-id="7ef090a7639d"><p local-id="eb754b292ee3"><strong>Owner</strong></p></th><td ac:local-id="245f5651f3b0"><p local-id="4050ab2bcd30">Praveen Futado</p></td></tr></tbody></table>

**On this page**

- [Overview](#overview)
- [VDI Details](#vdi-details)
- [Connecting to Your VDI](#connecting-to-your-vdi)
- [Managing Your VDI](#managing-your-vdi)
- [FAQ](#faq)
