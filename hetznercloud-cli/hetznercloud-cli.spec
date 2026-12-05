Name:           hetznercloud-cli
Version:        1.72.1
Release:        1%{?dist}
Summary:        CLI for Hetzner Cloud

License:        MIT
URL:            https://github.com/hetznercloud/cli
Source0:        https://github.com/hetznercloud/cli/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  go-rpm-macros
BuildRequires:  golang

%global debug_package %{nil}

%description
hetznercloud-cli is a command-line interface for managing Hetzner Cloud resources.

%prep
%autosetup -n cli-%{version}

%build
go build \
  -buildmode=pie \
  -trimpath \
  -o hcloud \
  ./cmd/hcloud

%install
install -Dpm 0755 hcloud %{buildroot}%{_bindir}/hcloud

%files
%license LICENSE
%doc README.md
%{_bindir}/hcloud

%changelog
* Sat Dec 05 2026 Frauke Dilg <frauke@dilg.dev> - 1.72.1-1
- Update to latest version
* Thu Dec 03 2026 Frauke Dilg <frauke@dilg.dev> - 1.72.0-1
- Update to latest version
* Thu Nov 26 2026 Frauke Dilg <frauke@dilg.dev> - 1.71.0-1
- Update to latest version
* Sun Oct 25 2026 Frauke Dilg <frauke@dilg.dev> - 1.70.2-1
- Update to latest version
* Fri Jul 17 2026 Frauke Dilg <frauke@dilg.dev> - 1.66.0-1
- Update to latest version
* Sun Jun 14 2026 Frauke Dilg <frauke@dilg.dev> - 1.65.0-1
- Initial automated Copr packaging
