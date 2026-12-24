# [svn] Configure Linux Terminal - tcsh shell prompt  & Konsole window with current Working directory

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analogdevicesprod.service-now.com/kb_view.do?sysparm_article=KB0011292</a></p><span id="source-system"></span><span id="servicenow"></span><table><tbody><tr><th>Source system</th><td>ServiceNow</td></tr><tr><th>KB number</th><td>KB0011292</td></tr><tr><th>Sys ID</th><td>a6998192838a565002cb9ff16daad397</td></tr><tr><th>Knowledge base</th><td>Analog IT Knowledge</td></tr><tr><th>ServiceNow category</th><td>Linux Terminals and command prompts</td></tr><tr><th>Workflow state</th><td>Published</td></tr><tr><th>Published</th><td>2024-11-25T00:00:00</td></tr><tr><th>Valid to</th><td>2025-11-25T00:00:00</td></tr><tr><th>Author</th><td>Ali Mansoor</td></tr><tr><th>Views / uses</th><td>0.0 / 6.0</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr><tr><th>Labels</th><td>Analog IT Knowledge, Linux Terminals and command prompts, Published</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Configure Linux Terminal - tcsh shell prompt  & Konsole window with current Working directory

# How to configure tcsh shell with current workin directory.

Please add the line mentioned below in the .cshrc.user

```
set prompt = '[%n@%m %/]$ 'This is in the format  [%n <user name> @%m <hostname>  %/<current working directory>] $
```

Eg: [amansoor@amansoor-lx01 /home/amansoor] $  
  
More detailed config will be explained in the bottom. 

# How to configure MATE Terminal window (GNOME) with the tittle of current working directory.

Please edit the .cshrc.user file and add the lines mentioned below  
----------------------------------------------------------------------------------------------------------------  
#SET the title with Host:Current Working Directory.  
switch ($TERM)  
case "xterm\*":  
alias precmd 'echo -n "\033]0;${HOST}:$cwd\007"'  
breaksw  
endsw  
----------------------------------------------------------------------------------------------------------------  
  
NB: To stop the lenghty hostname, Please remove the part " ${HOST}: "  
----------------------------------------------------------------------------------------------------------------  
  
After adding these lines please source .cshrc or take a new terminal.   
then the changes will be updated.   
  
See the Screenshot below,   
First terminal is the result when we removed " ${HOST}: " and showing only current working directory  
And the second terminal is showing **Host : Curent path**  
  
![2299c192-MATE-Terminal-with-Current-working-Directory-title.jpg](../../../../assets/337281113/2299c192-MATE-Terminal-with-Current-working-Directory-title.jpg){ width="797" }

# MATE Terminal window (GNOME) with tittle of CWDirectory only end path as title.

Using set prompt,  instead of using directory's full path we can insert the string in the prompt:

> ```
> ###################################################################################
> #                            TERMINAL CUSTOMIZATION                               #
> ###################################################################################
>
> # Colors!
> set     red="%{\033[1;31m%}"
> set     green="%{\033[0;32m%}"
> set     yellow="%{\033[1;33m%}"
> set     blue="%{\033[1;34m%}"
> set     magenta="%{\033[1;35m%}"
> set     cyan="%{\033[1;36m%}"
> set     white="%{\033[0;37m%}"
> set     end="%{\033[0m%}" 
>
> switch ($TERM)
>     case "xterm*":
>       set prompt="[${green}%n${blue}@%m  ${red}%P ${cyan}%~ %{\033]0;[%c]\007%} ${white}]%#"
>         breaksw
>     default:
>         set prompt="tcsh%# "
>         breaksw
> endsw
> ```

Important option is %{\033]0;[%c]\007%}  
In this  if it is home we will get ~/path.   
![e699c192-gnome-terminal-title-PWD-final-path.jpg](../../../../assets/337281113/e699c192-gnome-terminal-title-PWD-final-path.jpg){ width="974" }

And we can make it simple with out predefined variables. adding it for making understand more  
 

```
switch ($TERM)
    case "xterm*":
     set prompt="%{\033[32m%}[%n@%m]%{\033[33m%}[%~] %{\033]0;[%c]\007%} %{\033[37m%}%# "
        breaksw
    default:
        set prompt="tcsh%# "
        breaksw
endsw
```

In this I have remove time with seconds.   
  
![ea998192-GNome-terminal-title-PWD-final-path-simple-method.jpg](../../../../assets/337281113/ea998192-GNome-terminal-title-PWD-final-path-simple-method.jpg){ width="978" }

Color codes and other info:

```
Colors 
%{\033[32m%} - Green
%{\033[33m%} - Yellow
%{\033[34m%} - blue
%{\033[34m%} - purple
%{\033[34m%} - cyan
%{\033[37m%} - white 

Important option of set prompt 
%{\033]0;[%c ]\007%} - helps to print title %c indicates the present working directory(end-dir (default colour)
```

**Solving Initial Title issue.**

Some times Title "Mate Terminal " may exist in the title even with the given parameters.  
Then Go to Edit > Profile Preferences   
  
![6e99c192-Mate-Inittial-Termina-Preferences.jpg](../../../../assets/337281113/6e99c192-Mate-Inittial-Termina-Preferences.jpg){ width="462" }  
  
in this Initial Title can be edited as per our wish, that will be displayed.   
And we can decide if we don't want initial title after running any command or if the path is changed.   
We can set the field  " When Terminal command set their own title : **Replace Initial Title** "   
This will replace the title after running any command in terminal, and **hostname and current working path** will be displayed.   
  
If we are using Append inital title, Initial Title (Mate Terminal) will be displayed in the last,   
Prepend will add it in the first part o terminal window and Keep will only show the Initial Title Mate Terminal   
  
![aa99c192-MATE-initial-title.jpg](../../../../assets/337281113/aa99c192-MATE-initial-title.jpg){ width="818" }

# How to configure Konsole (KDE) window with tittle of current working directory.

Please take a new terminal and Go to it's Settings.   
And then Manage profiles.   
  
![e299c192-Konsole-Manage-profile..jpg](../../../../assets/337281113/e299c192-Konsole-Manage-profile..jpg){ width="601" }  
  
Create a new profile and give a name. 

![2699c192-Konsole-New-profile.jpg](../../../../assets/337281113/2699c192-Konsole-New-profile.jpg){ width="475" }

Then Set it as the default profile.

![aa99c192-Konsole-Default-profile.jpg](../../../../assets/337281113/aa99c192-Konsole-Default-profile.jpg){ width="456" }

And then we need to Edit the current profile 

![6e99c192-Konsole-Edit-Current-profile.jpg](../../../../assets/337281113/6e99c192-Konsole-Edit-Current-profile.jpg){ width="471" }

Then we can go to the TAB > Tabs   
In the section of Tab Titles, we can edit th Tab title format and Remote tab title format.   
if we are clicking on the Insert combo > we can see the available variables and their descriptions in it.   
  
![2299c192-Konsole-Edit-profile-Tab.jpg](../../../../assets/337281113/2299c192-Konsole-Edit-profile-Tab.jpg){ width="806" }

I had tested with %D : %n  ( Curret Directoy (Long) : Program name ) 

![e699c192-Konsole-With-Current-path-as-title.jpg](../../../../assets/337281113/e699c192-Konsole-With-Current-path-as-title.jpg){ width="686" }

# Auto color in ls command (tcsh)

#for auto color in ls  
alias ls ls --color=auto

# More about Configure tcsh shell with current workin directory.

We can customize tcsh shell with [usernme@hostname](mailto:usernme@hostname) and time with colors for each parameters.   
Below lines can be added in .cshrc.user . 

###################################################################################  
#                            TERMINAL CUSTOMIZATION                               #  
###################################################################################

# Colors!  
set     red="%{\033[1;31m%}"  
set   green="%{\033[0;32m%}"  
set  yellow="%{\033[1;33m%}"  
set    blue="%{\033[1;34m%}"  
set magenta="%{\033[1;35m%}"  
set    cyan="%{\033[1;36m%}"  
set   white="%{\033[0;37m%}"  
set     end="%{\033[0m%}" 

#Prompt settings for [user@hostname time\_with\_seconds PWD]  
set prompt="[${green}%n${blue}@%m  ${red}%P ${cyan}%~ ${white}]${end} "

Above terminal with colorful shell with time and Present working directory was configured with this " set prompt " and it's options    
  
**More options (variables)  of  " set prompt"**

```
%/  The current working directory.
%~  The current working directory, but with one's  home  direc‐
    tory  represented  by `~' and other users' home directories
    represented  by  `~user'  as  per  Filename   substitution.
    `~user'  substitution happens only if the shell has already
    used `~user' in a pathname in the current session.
%c[[0]n], %.[[0]n]
    The trailing component of the current working directory, or
    n  trailing  components if a digit n is given.  If n begins
    with `0', the number  of  skipped  components  precede  the
    trailing  component(s)  in the format `/<skipped>trailing'.
    If the ellipsis shell variable is set,  skipped  components
    are  represented  by  an  ellipsis  so  the  whole  becomes
    `...trailing'.  `~' substitution is done as in `%~'  above,
    but  the  `~'  component  is ignored when counting trailing
    components.
%C  Like %c, but without `~' substitution.
%h, %!, !
    The current history event number.
%M  The full hostname.
%m  The hostname up to the first `.'.
%S (%s)
    Start (stop) standout mode.
%B (%b)
    Start (stop) boldfacing mode.
%U (%u)
    Start (stop) underline mode.
%t, %@
    The time of day in 12-hour AM/PM format.
%T  Like `%t', but in 24-hour format (but see  the  ampm  shell
    variable).
%p  The  `precise'  time  of  day in 12-hour AM/PM format, with
    seconds.
%P  Like `%p', but in 24-hour format (but see  the  ampm  shell
    variable).
\c  c is parsed as in bindkey.
^c  c is parsed as in bindkey.
%%  A single `%'.
%n  The user name.
%N  The effective user name.
%j  The number of jobs.
%d  The weekday in `Day' format.
%D  The day in `dd' format.
%w  The month in `Mon' format.
%W  The month in `mm' format.
%y  The year in `yy' format.
%Y  The year in `yyyy' format.
%l  The shell's tty.
%L  Clears  from the end of the prompt to end of the display or
    the end of the line.
%$  Expands the shell or environment variable name  immediately
    after the `$'.
```
