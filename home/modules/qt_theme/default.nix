{ config, pkgs, ... }:

# Path to this position. Relative links cannot be used directly to reference current file
# let current_path = "${builtins.toString ./.}"; in
let current_path = "${config.home.homeDirectory}/Code/Wojtryb-Nixos/home/modules/qt_theme"; in
{
  home.file.".config/konsolerc".source = config.lib.file.mkOutOfStoreSymlink "${current_path}/konsolerc";
  home.file.".config/kwriterc".source = config.lib.file.mkOutOfStoreSymlink "${current_path}/kwriterc";
}
