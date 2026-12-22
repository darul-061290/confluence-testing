# How to Set Up Pidgin on Linux – Updated

## Overview

Pidgin is an instant messaging client available on Linux desktops and VDIs. On RHEL 8 you add your ADI account using the **Bonjour** protocol. This guide walks through the setup from start to finish.

!!! info
    Bonjour is a local-network chat protocol. It lets you chat with other Pidgin users on the same network. It does not use a password.

## What You Need

- Access to a RHEL 8 Linux machine or VDI.
- Your ADI email address.

## Set Up Pidgin

1. Open a terminal on your RHEL 8 machine and run `pidgin`. The **Welcome to Pidgin** window opens. If it does not, open the Buddy List and select **Accounts > Manage Accounts**.
2. Click **Add...**.
3. On the **Basic** tab, enter the values in the table below.

<span id="field"></span><span id="what-to-enter"></span>

| Field | What to enter |
| --- | --- |
| Protocol | **Bonjour** |
| Username | Your ADI email address, for example `first.last@analog.com` |
| Local alias | The name you want others to see, for example your first name |
| Use this buddy icon for this account | Optional. Select it to show a picture next to your name. |

**Screenshot:** Add Account window with Bonjour selected.

4. Click **Add**.
5. Your account is now enabled. The **Buddy List** window shows your status as **Available**.

**Screenshot:** Buddy List window showing the Buddies menu and the Available status.

## Use Pidgin

Use the menus in the Buddy List window:

<span id="menu"></span><span id="what-you-can-do"></span>

| Menu | What you can do |
| --- | --- |
| **Buddies > New Instant Message** (Ctrl+M) | Start a chat with a person. |
| **Buddies > Add Buddy** (Ctrl+B) | Add a person to your buddy list. |
| **Buddies > Add Group** | Create a group to organize your buddies. |
| **Buddies > Quit** (Ctrl+Q) | Close Pidgin. |
| Status box | Set your status, such as **Available**, and enter a status message. |

## Change or Remove an Account

1. In the Buddy List, select **Accounts > Manage Accounts**.
2. Select your account, then click **Modify...** to change it or **Delete** to remove it.

## Troubleshooting

<span id="what-you-see"></span><span id="what-to-do"></span>

| What you see | What to do |
| --- | --- |
| `pidgin`: command not found | Pidgin is not installed on this machine. Submit a ticket to Engineering IT and ask for it to be installed. |
| The Pidgin window does not open | Pidgin needs a graphical session. Run it from your VDI desktop or a terminal with X11 forwarding enabled. |
| The account stays offline | Open **Accounts > Manage Accounts** and check that the account is enabled. Check that the username is your full ADI email address. |
| I cannot see other people | Bonjour finds only people on your local network who also use Bonjour. Add them from **Buddies > Add Buddy**. |

## Office Communicator (Older Setup)

Some older Linux desktops use the **Office Communicator** protocol instead of Bonjour. If Office Communicator appears in your Protocol list, use these steps.

1. Run `pidgin`, click **Add**, and set **Protocol** to **Office Communicator**.
2. Enter your ADI email address as the **Username**, `analog\userid` as the **Login**, your ADI network password, and your display name as the **Local alias**.
3. Click **Add**.
4. When asked to verify SSL certificates, click **Accept** for `nwdlyncint.ad.analog.com`, `lyncdiscoverinternal.analog.com` and `nwdlyncpool.ad.analog.com`.

## Support

If you still cannot connect, submit a ticket to [Engineering IT](https://getit.corpnt.analog.com/sc/catalog.product.aspx?parent_category_id=&category_id=Tools&product_id=IT%5FSupport%5FTicket).

<span id="audience"></span><span id="user"></span>

|  |  |
| --- | --- |
| **Audience** | User |
| **Document Type** | How-to article |
| **Related tool or process** | Pidgin, Linux, RHEL 8 |
| **Author** | Praveen Futado |
| **Owner** | Praveen Futado |

**On this page**
