{
  description = "csv-cleaner-lite - free lite CSV cleaner CLI (up to 50 data rows)";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  };

  outputs =
    { self, nixpkgs }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "x86_64-darwin"
        "aarch64-darwin"
      ];
      forAllSystems = nixpkgs.lib.genAttrs systems;
    in
    {
      packages = forAllSystems (
        system:
        let
          pkgs = nixpkgs.legacyPackages.${system};
          csv-cleaner-lite = pkgs.python3Packages.buildPythonApplication (finalAttrs: {
            pname = "csv-cleaner-lite";
            version = "0.1.2";
            pyproject = true;

            src = pkgs.fetchPypi {
              pname = "csv_cleaner_lite";
              inherit (finalAttrs) version;
              hash = "sha256-m9mEc10IKxS1hKIstHQtRVaJpyIT6m1MTzRdJa0dNkQ=";
            };

            build-system = [ pkgs.python3Packages.setuptools ];

            meta = {
              homepage = "https://bailey3039.github.io/csv-cleaner-toolkit/";
              description = "Clean a CSV file: trim whitespace, drop empty rows/columns, remove exact duplicates (free lite tier, up to 50 data rows)";
              license = pkgs.lib.licenses.mit;
              mainProgram = "csv-cleaner-lite";
            };
          });
        in
        {
          default = csv-cleaner-lite;
          inherit csv-cleaner-lite;
        }
      );

      apps = forAllSystems (system: {
        default = {
          type = "app";
          program = "${self.packages.${system}.default}/bin/csv-cleaner-lite";
        };
      });
    };
}
