# Configure Google Chrome as the Default Browser in ETX

**Original:** [https://analog-ee.atlassian.net/spaces/EEKMS/pages/491683842/Configure+Google+Chrome+as+the+Default+Browser+in+ETX](configure-google-c.md)

<span id="source-system"></span><span id="confluence"></span>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 491683842 |
| Space | EEKMS |
| Created | 2026-09-10T22:38:19.374Z |
| Created by | Nandha Kannan |
| Last updated | 2026-09-10T22:58:37.469Z |
| Last updated by | Nandha Kannan |
| Version | 2 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

!!! info
    This guide removes custom Firefox associations and configures a local Google Chrome launcher as the default browser for HTTP, HTTPS, and HTML content.

# Remove Custom Firefox Associations

Use these commands to remove references to the generated **Firefox launcher** and allow the system to use its default settings or prompt you to choose an application.

1. Back up the existing MIME association file:

   ```bash
   cp ~/.config/mimeapps.list ~/.config/mimeapps.list.bak
   ```
2. Remove all lines referencing the custom Firefox launcher:

   ```bash
   sed -i '/userapp-Firefox/d' ~/.config/mimeapps.list
   ```

## Optional cleanup

If the generated launcher is no longer needed, remove it:

```bash
rm -f ~/.local/share/applications/userapp-Firefox-IQ96S3.desktop
```

# Create a Custom Google Chrome Launcher

1. Create the local applications directory:

   ```bash
   mkdir -p ~/.local/share/applications
   ```
2. Create the launcher file:

   ```bash
   nano ~/.local/share/applications/google-chrome.desktop
   ```

   Paste the following content into the editor:

   ```ini
   [Desktop Entry]
   Version=1.0
   Name=Google Chrome
   Comment=Access the Internet
   Exec=/cad/adi/apps/gnu/linux/x86_64/8/local/chrome/122/chrome %U
   Terminal=false
   Icon=google-chrome
   Type=Application
   Categories=Network;WebBrowser;
   MimeType=text/html;text/xml;application/xhtml+xml;x-scheme-handler/http;x-scheme-handler/https;
   ```

   Save the file using **Ctrl+X**, confirm with **Yes**, and keep the exact filename `google-chrome.desktop`.  
     
   Here I customized only the specified Chrome version: **“/cad/adi/apps/gnu/linux/x86\_64/8/local/chrome/122/chrome”**. Change the path to match your version.
3. Make the launcher executable:

   ```bash
   chmod +x ~/.local/share/applications/google-chrome.desktop
   ```
4. Replace the old Firefox launcher in the MIME associations:

   ```bash
   sed -i 's/userapp-Firefox-IQ96S3\.desktop/google-chrome.desktop/g' ~/.config/mimeapps.list
   ```
5. Set Chrome as the default handler for browser-related MIME types:

   ```bash
   xdg-mime default google-chrome.desktop x-scheme-handler/http
   xdg-mime default google-chrome.desktop x-scheme-handler/https
   xdg-mime default google-chrome.desktop text/html
   ```
6. Set Chrome as the default KDE browser. The command below tries KDE 5 first and then KDE 6:

   ```bash
   kwriteconfig5 --file kdeglobals --group General --key BrowserApplication "google-chrome.desktop" 2>/dev/null || kwriteconfig6 --file kdeglobals --group General --key BrowserApplication "google-chrome.desktop" 2>/dev/null
   ```

!!! note
    Confirm that the Chrome executable exists at `/cad/adi/apps/gnu/linux/x86_64/8/local/chrome/122/chrome`. If the path changes, update the `Exec` line in the desktop launcher and make the file executable again.

# Verify the Configuration

1. Check the default HTTPS handler:

   ```bash
   xdg-mime query default x-scheme-handler/https
   ```

   The expected result is:

   ```text
   google-chrome.desktop
   ```
2. Test the configuration by opening the Jira or Confluence site:

   ```bash
   xdg-open "https://analog-ee.atlassian.net"
   ```

!!! tip
    When the MIME query returns `google-chrome.desktop` and the test URL opens in Chrome, the default browser configuration is complete.
