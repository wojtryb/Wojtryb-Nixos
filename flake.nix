{
  description = "Your new nix config";

  inputs = {
    # Nixpkgs
    nixpkgs.url = "github:nixos/nixpkgs/nixos-26.05";
    unstable.url = "github:nixos/nixpkgs/nixos-unstable";

    # Home manager
    home-manager.url = "github:nix-community/home-manager/release-26.05";
    home-manager.inputs.nixpkgs.follows = "nixpkgs";

    blender-cuda.url = "github:adithyagenie/blender-cuda-nixos";
  };

  outputs = {
    self,
    nixpkgs,
    home-manager,
    blender-cuda,
    ...
  } @ inputs: let
    system = "x86_64-linux";
    pkgs-unstable = inputs.unstable.legacyPackages.${stdenv.hostPlatform.system};
  in {
    # NixOS configuration entrypoint
    nixosConfigurations = {
      trybstation = nixpkgs.lib.nixosSystem {
        inherit system;
        specialArgs = {inherit inputs; inherit pkgs-unstable;};
        # > Our main nixos configuration file <
        # modules = [./machine/configuration.nix];
        modules = [
          ./machine/configuration.nix
          ({ pkgs, ... }: {
            environment.systemPackages = [
              blender-cuda.packages.${pkgs.system}.blender-with-cuda-unstable
            ];
          })
        ];
      };
    };

    # Standalone home-manager configuration entrypoint
    homeConfigurations = {
      "wojtryb@trybstation" = home-manager.lib.homeManagerConfiguration {
        # Home-manager requires 'pkgs' instance
        pkgs = nixpkgs.legacyPackages.x86_64-linux;
        extraSpecialArgs = {inherit inputs;};
        # > Our main home-manager configuration file <
        modules = [./home/home.nix];
      };
    };
  };
}