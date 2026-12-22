# Keyboard language file in the ETX profile.

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="keyboard-language.md">https://analog-ee.atlassian.net/spaces/EEKMS/pages/109842790/Keyboard+language+file+in+the+ETX+profile.</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>109842790</td></tr><tr><th>Space</th><td>EEKMS</td></tr><tr><th>Created</th><td>2023-11-28T07:44:49.127Z</td></tr><tr><th>Created by</th><td>Ali Mansoor</td></tr><tr><th>Last updated</th><td>2025-02-27T07:15:24.577Z</td></tr><tr><th>Last updated by</th><td>Former user (Deleted)</td></tr><tr><th>Version</th><td>9</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>user, troubleshooting-article, engineering-infrastructure, etx, eekms-kb-article</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Issue

Sometimes, The ETX keyboard language changes automatically, and it is difficult to work in the terminal with an unknown language.   
This is happening when the ETX profile settings are configured with the Primary keyboard file Auto-Select.

# Solution

To resolve this issue, do the following:

1. Move the cursor on the active session and we can see the session details in an information  icon.  

   ![image-2023-11-28_13-22-28.png](../../../assets/109842790/image-2023-11-28_13-22-28.png)
2. Click on it and then we will get other windows with the details of current session.  

   ![image-2023-11-28_13-34-13.png](../../../assets/109842790/image-2023-11-28_13-34-13.png)
3. Select the tab **Quick settings** and then we can edit the Primary Keyboard file.   

   ![image-2023-11-28_13-35-53.png](../../../assets/109842790/image-2023-11-28_13-35-53.png)

     
   it will be Auto Select. We can select our Keyboard file apt to our Geo-location and language.   
     
   The **us.kbf** (keyboardfile) is the widely used keyboard for Indian and US English users. So, we can select us.kbf.   
   UK English users can select their keyboard **uk101.kbf** or **uk102.kbf.**Each user can select their keyboard files and apply changes, and it will fix the issue.

## Keyboard file settings in custom profile

We can copy a profile and customize the ETX Profile.

1. Move cursor on the thumbnail of default profile.
2. Then we can copy the profile. And we can give a name to it.   

   ![image-2023-11-28_13-45-50.png](../../../assets/109842790/image-2023-11-28_13-45-50.png)
3. Then save and edit the settings.
4. Then go to Advanced Mode.  

   ![image-2023-11-28_13-46-58.png](../../../assets/109842790/image-2023-11-28_13-46-58.png)

   ![image-2023-11-28_13-47-54.png](../../../assets/109842790/image-2023-11-28_13-47-54.png)
5. Then Select from the the Side tab **" Input"**  
   Here we can select the Keyboard files for Primary and Alternate keyboard file.
6. Select the required keyboard file and save. This will be permanent for the sessions from this profile.
7. There are 2 options for Keyboard:
   1. Primary keyboard file
   2. Alternate keyboard file  

      ![image-2023-11-28_14-1-59.png](../../../assets/109842790/image-2023-11-28_14-1-59.png)
<span id="audience"></span><span id="who-is-this-article-intended-for-select-from-system-admin-user-or-support-agent-user-1091131"></span>

<table class="relative-table wrapped" style="letter-spacing: 0.0px;width: 96.0936%;"><colgroup><col style="width: 26.3459%;"/><col style="width: 73.7038%;"/></colgroup><tbody><tr><th>Audience</th><td><div class="content-wrapper"><p><ac:placeholder>Who is this article intended for? Select from System Admin, User, or Support Agent.</ac:placeholder></p><p></p></div></td></tr><tr><th>Document Type</th><td><div class="content-wrapper"><p><ac:placeholder>What type of document is this?  Select from How-to article, Troubleshooting article, Informational Article, or FAQ.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">Related tool or process</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which tool or process is this article related to? Select from the list of options.</ac:placeholder></p><p></p></div></td></tr><tr><th colspan="1">UDE Function</th><td colspan="1"><div class="content-wrapper"><p><ac:placeholder>Which UDE Functional area does this relate to? </ac:placeholder></p><p></p></div></td></tr><tr><th>Author</th><td><div class="content-wrapper"><p></p></div></td></tr><tr><th colspan="1">Contributors</th><td colspan="1"><div class="content-wrapper"><p></p><p><em>[contributors macro removed in this copy — reports on the copy, not the original]</em></p><p></p></div></td></tr><tr><th>Date updated</th><td><div class="content-wrapper"><p></p><p><em>[lastmodifieddate macro removed in this copy — reports on the copy, not the original]</em></p><p class="auto-cursor-target"><br/></p><p></p></div></td></tr></tbody></table>
