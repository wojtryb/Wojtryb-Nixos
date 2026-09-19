{ config, pkgs, ... }:

# Path to this position. Relative links cannot be used directly to reference current file
# let current_path = "${builtins.toString ./.}"; in
let current_path = "${config.home.homeDirectory}/piotr_system/home/modules/qt_theme"; in
{
  home.file.".config/konsolerc".source = config.lib.file.mkOutOfStoreSymlink "${current_path}/konsolerc";
  home.file.".config/kwriterc".source = config.lib.file.mkOutOfStoreSymlink "${current_path}/kwriterc";
  home.file.".local/share/konsole/Profile 1.profile".source = config.lib.file.mkOutOfStoreSymlink "${current_path}/Profile 1.profile";
}
