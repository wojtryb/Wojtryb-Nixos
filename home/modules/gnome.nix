{
  lib,
  config,
  pkgs,
  ...
}:
{

  # TIP: Run "dconf watch /" to see what variables change when interacting with GUI

  home.sessionVariables = {
    # QT_STYLE_OVERRIDE = "adwaita-dark";
    QT_SCALE_FACTOR = 1.0;  # SCALE
    HISTCONTROL="ignorespace"; # Ignore "cd" commands made by dolphin
  };

  gtk = {
    enable = true;
    iconTheme = {
      name = "candy-icons";
      package = pkgs.candy-icons;
    };
    cursorTheme = {
      name = "Numix-Cursor";
      package = pkgs.numix-cursor-theme;
      size = 32;
    };
  };
  
  dconf.enable = true;
  dconf.settings = {

    # Apps in the dock
    "org/gnome/shell" = { favorite-apps = [
      "org.kde.dolphin.desktop"
      "firefox.desktop"
      "org.kde.konsole.desktop"
      "davinci-resolve-studio.desktop"
      "gimp.desktop"
      "unison.desktop"
    ]; };

    # Power settings
    "org/gnome/settings-daemon/plugins/power" = {
      power-button-action = "interactive"; # Ask for confirmation to shut down (power button is mapped on keyboard)
      sleep-inactive-ac-type = "nothing"; # Never suspend desktop
    };
    "org/gnome/desktop/session" = { idle-delay = lib.gvariant.mkUint32 90; }; # Power off screen after that many seconds

    # Mutlitasking
    "org/gnome/desktop/interface" = {
      text-scaling-factor = 1.4;  # SCALE
      enable-hot-corners = false; # Disable overview on hover in top-left corner
      color-scheme = "prefer-dark"; # Use dark gnome theme
      accent-color = "orange";
    };
    "org/gnome/mutter" = {
      edge-tiling = true; # Drag windows to top, left and right to snap them
      dynamic-workspaces = false; # Use fixed number of workspaces
      workspaces-only-on-primary = true; # Workspaces affect only main monitor
      attach-modal-dialogs = false;
      center-new-windows = true;
    };
    "org/gnome/desktop/wm/preferences" = {
      action-double-click-titlebar = "none";
      action-middle-click-titlebar = "none";
      action-right-click-titlebar = "menu";
      button-layout = "icon:close";
      resize-with-right-button = false;
      num-workspaces = 6; # Amount of workspaces
      mouse-button-modifier = "<Super>";
    };
    "org/gnome/shell/app-switcher" = { current-workspace-only = false; }; # Allow cycling between apps on different workspaces

    # Appearance
    "org/gnome/desktop/background" = {
      picture-uri = "file:///run/current-system/sw/share/backgrounds/gnome/blobs-l.svg";
      picture-uri-dark = "file:///run/current-system/sw/share/backgrounds/gnome/blobs-d.svg";
      primary-color = "#241f31";
    };
    "org/gnome/desktop/screensaver" = {
      picture-uri = "file:///run/current-system/sw/share/backgrounds/gnome/blobs-l.svg";
      primary-color = "#241f31";
      lock-enabled = false;
    };

    # Mouse and Touchpad
    "org/gnome/desktop/peripherals/mouse" = {
      left-handed = false;
      speed = -0.22;
      accel-profile = "default";
      natural-scroll = false;
    };
    "org/gnome/desktop/peripherals/touchpad" = { send-events = "disabled"; };

    # Keyboard
    "org/gnome/settings-daemon/plugins/media-keys" = {
      previous = [ "AudioPrev" ];
      play = [ "AudioPlay" ];
      next = [ "AudioNext" ];
      reboot = [ "<Control>PowerOff" ];
      volume-down = [ "F11" ];
      volume-up = [ "F12" ];
    };
    "org/gnome/desktop/wm/keybindings" = { close = [ "<Control>grave" ]; };
    "org/gnome/mutter" = { overlay-key = "Super"; };

    # Graphics Tablet
    "org/gnome/desktop/peripherals/tablets/056a:0317" = {
      mapping = "absolute";
      left-handed = false;
      output = ["" "" ""];
      keep-aspect = true;
    };
    "org/gnome/desktop/peripherals/stylus/51803643" = {
      pressure-curve = [0 50 50 100];    
      button-action = "middle";
      secondary-button-action = "keybinding";
      secondary-button-keybinding = "p";
      # secondary-button-action = "right";
      tertiary-button-action = "default";
    };

    # Enable gnome extensions
    "org/gnome/shell" = {
      disable-user-extensions = false;
      disabled-extensions = [];
      enabled-extensions = [
        "just-perfection-desktop@just-perfection"
        "dash-to-dock@micxgx.gmail.com"
        "blur-my-shell@aunetx"
        "audio-switch-shortcuts@dbatis.github.com"
      ];
    };

    # Extension: Blur my Shell
    "org/gnome/shell/extensions/blur-my-shell/panel" = { blur = false; };
    "org/gnome/shell/extensions/blur-my-shell/overview" = { blur = true; };
    "org/gnome/shell/extensions/blur-my-shell/appfolder" = {
      blur = true;
      sigma = 30;
      brightness = 60;
      style-dialogs = 1;
    };
    "org/gnome/shell/extensions/blur-my-shell/dash-to-dock" = { blur = false; };
    "org/gnome/shell/extensions/blur-my-shell/applications" = {
      blur = true;
      sigma = 36;
      brightness = 1.0;
      opacity = 216;
      dynamic-opacity = false;
      blur-on-overview = false;
      enable-all = false;
      whitelist = [ "org.kde.dolphin" "org.kde.konsole" ];
    };

    # Extension: Dash to Dock
    "org/gnome/shell/extensions/dash-to-dock" = {
      dock-fixed = false;
      autohide = false;
      intellihide = false;
      dash-max-icon-size = 58;
      show-favorites = true;
      show-running = true;
      isolate-workspaces = false;
      scroll-to-focused-application = true;
      show-show-apps-button = true;
      show-trash = false;
      show-mounts = false;
      hot-keys = true;
      hotkeys-overlay = false;
      hotkeys-show-dock = true;
      click-action = "cycle-windows";
      shift-click-action = "launch";
      middle-click-action = "launch";
      scroll-action = "do-nothing";
      custom-theme-shrink = false;
      disable-overview-on-startup = false;
      apply-custom-theme = false;
      running-indicator-style = "DOTS";
      custom-theme-customize-running-dots = true;
      custom-theme-running-dots-color = "rgb(0,0,0)";
      custom-theme-running-dots-border-color = "rgb(255,255,255)";
      custom-theme-running-dots-border-width = 6;
      custom-background-color = false;
      transparency-mode = "FIXED";
      background-opacity = 0.0;
    };

    # Extension: Just Perfection
    "org/gnome/shell/extensions/just-perfection" = {

      # Visibility panel
      panel = false;
      panel-in-overview = true;
      activities-button = true;
      clock-menu = true;
      accessibility-menu = false;
      quick-settings = true;
      calendar = true;
      events-button = false;
      search = false;
      dash = true;
      show-apps-button = true;
      osd = true;
      workspace-popup = true;
      workspace = true;
      workspaces-in-app-grid = true;
      window-preview-close-button = true;
      window-preview-caption = false;
      background-menu = false;
      ripple-box = false;
      window-menu = true;
      window-menu-take-screenshot-button = false;

      # Behavior panel
      workspace-wrap-around = false;
      workspace-peek = true;
      workspace-thumbnail-to-main-view = false;
      window-demands-attention-focus = false;
      window-maximized-on-create = false;
      type-to-search = true;
      workspace-switcher-should-show = true;
      overlay-key = true;
      double-super-to-appgrid = false;
      switcher-popup-delay = false;

      # Extension: Customize panel
      accent-color-icon = false;
      top-panel-position = 0;
      clock-menu-position = 0;
      workspace-switcher-size = 12;
      animation = 7;
      notification-banner-position = 1;
    };

      # Audio shortcut
    "org/gnome/shell/extensions/audio-switch-shortcuts" = {
      cycle-output-hotkey = [ "F10" ];
      show-notifications = true;
      show-indicator = false;
      play-audio-alert = true;
      audio-devices = ''[
        {"id":8,"name":"Headphones - Blackwire C3220 Headset","type":"OUTPUT","cycled":true,"active":true},
        {"id":9,"name":"Digital Output (S/PDIF) - Blackwire C3220 Headset","type":"OUTPUT","cycled":false,"active":true},
        {"id":12,"name":"Analog Output - AC511 Sound Bar","type":"OUTPUT","cycled":true,"active":true},
        {"id":13,"name":"Digital Output (S/PDIF) - AC511 Sound Bar","type":"OUTPUT","cycled":false,"active":true},
        {"id":19,"name":"Digital Output (S/PDIF) - Family 17h (Models 00h-0fh) HD Audio Controller","type":"OUTPUT","cycled":false,"active":true},
        {"id":6,"name":"Headset Microphone - Blackwire C3220 Headset","type":"INPUT","cycled":false,"active":true},
        {"id":7,"name":"Digital Input (S/PDIF) - Blackwire C3220 Headset","type":"INPUT","cycled":false,"active":true},
        {"id":10,"name":"Line In - AC511 Sound Bar","type":"INPUT","cycled":false,"active":true},
        {"id":11,"name":"Digital Input (S/PDIF) - AC511 Sound Bar","type":"INPUT","cycled":false,"active":true}
      ]
      '';
    };
  };
}
