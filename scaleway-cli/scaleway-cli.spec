Name:           scaleway-cli
Version:        2.69.0
Release:        1%{?dist}
Summary:        CLI for Scaleway Cloud

License:        Apache License 2.0
URL:            https://github.com/scaleway/scaleway-cli
Source0:        https://github.com/scaleway/scaleway-cli/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  go-rpm-macros
BuildRequires:  golang >= 1.27.1

%global debug_package %{nil}

%description
scaleway-cli is a command-line interface for managing Scaleway Cloud resources.

%prep
%autosetup -n scaleway-cli-%{version}

%build
go build \
  -buildmode=pie \
  -trimpath \
  -o scw \
  ./cmd/scw

%install
install -Dpm 0755 scw %{buildroot}%{_bindir}/scw

%files
%license LICENSE
%doc README.md
%{_bindir}/scw

%changelog
* Thu Dec 17 2026 Frauke Dilg <frauke@dilg.dev> - 2.69.0-1
- Update to latest version
* Mon Nov 30 2026 Frauke Dilg <frauke@dilg.dev> - 2.68.0-1
- Update to latest version
* Mon Nov 23 2026 Frauke Dilg <frauke@dilg.dev> - 2.67.0-1
- Update to latest version
* Thu Nov 19 2026 Frauke Dilg <frauke@dilg.dev> - 2.66.2-1
- Update to latest version
* Wed Nov 18 2026 Frauke Dilg <frauke@dilg.dev> - 2.66.1-1
- Update to latest version
* Thu Nov 12 2026 Frauke Dilg <frauke@dilg.dev> - 2.66.0-1
- Update to latest version
* Sun Oct 25 2026 Frauke Dilg <frauke@dilg.dev> - 2.65.2-1
- Update to latest version
* Fri Jul 17 2026 Frauke Dilg <frauke@dilg.dev> - 2.58.3-1
- Update to latest version
* Sun Jun 14 2026 Frauke Dilg <frauke@dilg.dev> - 2.56.3-1
- Initial automated Copr packaging