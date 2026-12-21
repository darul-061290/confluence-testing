# Keyboard language file in the ETX profile.

**Original:** <https://analog-ee.atlassian.net/spaces/EEKMS/pages/109842790/Keyboard+language+file+in+the+ETX+profile.>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 109842790 |
| Space | EEKMS |
| Created | 2023-11-28T07:44:49.127Z |
| Created by | Ali Mansoor |
| Last updated | 2025-02-27T07:15:24.577Z |
| Last updated by | Former user (Deleted) |
| Version | 9 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |
| Labels | user, troubleshooting-article, engineering-infrastructure, etx, eekms-kb-article |

*This page is a read-only copy. Edits belong on the original.*

# Issue

Sometimes, The ETX keyboard language changes automatically, and it is difficult to work in the terminal with an unknown language.   
This is happening when the ETX profile settings are configured with the Primary keyboard file Auto-Select.

# Solution

To resolve this issue, do the following:

1. Move the cursor on the active session and we can see the session details in an information  icon.  

   *[attachment not copied: image-2023-11-28\_13-22-28.png]* [open the file](https://confluence.analog.com/download/attachments/109842790/image-2023-11-28_13-22-28.png)
2. Click on it and then we will get other windows with the details of current session.  

   *[attachment not copied: image-2023-11-28\_13-34-13.png]* [open the file](https://confluence.analog.com/download/attachments/109842790/image-2023-11-28_13-34-13.png)
3. Select the tab **Quick settings** and then we can edit the Primary Keyboard file.   

   *[attachment not copied: image-2023-11-28\_13-35-53.png]* [open the file](https://confluence.analog.com/download/attachments/109842790/image-2023-11-28_13-35-53.png)

     
   it will be Auto Select. We can select our Keyboard file apt to our Geo-location and language.   
     
   The **us.kbf** (keyboardfile) is the widely used keyboard for Indian and US English users. So, we can select us.kbf.   
   UK English users can select their keyboard **uk101.kbf** or **uk102.kbf.**Each user can select their keyboard files and apply changes, and it will fix the issue.

## Keyboard file settings in custom profile

We can copy a profile and customize the ETX Profile.

1. Move cursor on the thumbnail of default profile.
2. Then we can copy the profile. And we can give a name to it.   

   *[attachment not copied: image-2023-11-28\_13-45-50.png]* [open the file](https://confluence.analog.com/download/attachments/109842790/image-2023-11-28_13-45-50.png)
3. Then save and edit the settings.
4. Then go to Advanced Mode.  

   *[attachment not copied: image-2023-11-28\_13-46-58.png]* [open the file](https://confluence.analog.com/download/attachments/109842790/image-2023-11-28_13-46-58.png)

   *[attachment not copied: image-2023-11-28\_13-47-54.png]* [open the file](https://confluence.analog.com/download/attachments/109842790/image-2023-11-28_13-47-54.png)
5. Then Select from the the Side tab **" Input"**  
   Here we can select the Keyboard files for Primary and Alternate keyboard file.
6. Select the required keyboard file and save. This will be permanent for the sessions from this profile.
7. There are 2 options for Keyboard:
   1. Primary keyboard file
   2. Alternate keyboard file  

      *[attachment not copied: image-2023-11-28\_14-1-59.png]* [open the file](https://confluence.analog.com/download/attachments/109842790/image-2023-11-28_14-1-59.png)

|  |  |
| --- | --- |
| Audience | Who is this article intended for? Select from System Admin, User, or Support Agent. |
| Document Type | What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ. |
| Related tool or process | Which tool or process is this article related to? Select from the list of options. |
| UDE Function | Which UDE Functional area does this relate to? |
| Author |  |
| Contributors | *[contributors macro removed in this copy — reports on the copy, not the original]* |
| Date updated | *[lastmodifieddate macro removed in this copy — reports on the copy, not the original]* |
