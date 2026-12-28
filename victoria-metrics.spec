%define debug_package %{nil}
%define __strip /bin/true

%global forgeurl https://github.com/VictoriaMetrics/VictoriaMetrics
Name:     VictoriaMetrics
Version:  1.158.0
%forgemeta
Release:  %autorelease
Summary:  High-performance, cost-effective and scalable time series database
License:  Apache-2.0
URL:      https://victoriametrics.com/
Source:  %{forgesource}
Source100: victoria-metrics.service
Source200: victoria-metrics.sysusers
Source300: victoria-metrics.sysconfig
Source500: victoria-metrics-start.sh
Source400: victoria-metrics-scrape.yml
Source600: vmagent.service
Source601: vmagent.sysconfig
Source610: vmalert.service
Source611: vmalert.sysconfig
Source620: vmauth.service
Source621: vmauth.sysconfig
Source700: vmagent.yml
Source701: auth.yml
BuildRequires:  gcc
BuildRequires:  golang
BuildRequires:  make
BuildRequires:  systemd-rpm-macros

%description
High-performance, cost-effective and scalable time series database.

%prep
%forgesetup

%build
make BUILDINFO_TAG=%{version} victoria-metrics vmagent vmalert vmalert-tool vmauth vmbackup vmrestore vmctl

%post
%systemd_post victoria-metrics.service vmagent.service vmalert.service vmauth.service

%preun
%systemd_preun victoria-metrics.service vmagent.service vmalert.service vmauth.service

%postun
%systemd_postun_with_restart victoria-metrics.service vmagent.service vmalert.service vmauth.service

%install
%{__install} -m 0644 -v -D -t %{buildroot}%{_unitdir} %{SOURCE100}
%{__install} -p -D -m 0755 %{SOURCE500} %{buildroot}%{_libexecdir}/victoria-metrics/start

%{__install} -m 0755 -v -D -t %{buildroot}%{_bindir} bin/victoria-metrics bin/vmagent bin/vmalert bin/vmalert-tool bin/vmauth bin/vmbackup bin/vmrestore bin/vmctl
%{__install} -p -D -m 0644 %{SOURCE200} %{buildroot}%{_sysusersdir}/victoria-metrics.conf

%{__install} -d -m 0755 %{buildroot}%{_sharedstatedir}/victoria-metrics

%{__install} -p -D -m 644 %{SOURCE300} %{buildroot}%{_sysconfdir}/sysconfig/victoria-metrics

%{__install} -d %{buildroot}%{_sysconfdir}/victoria-metrics
%{__install} -p -D -m 0644 %{SOURCE400} %{buildroot}%{_sysconfdir}/victoria-metrics/scrape.yml
%{__install} -p -D -m 0644 %{SOURCE600} %{buildroot}%{_unitdir}/vmagent.service
%{__install} -p -D -m 0644 %{SOURCE601} %{buildroot}%{_sysconfdir}/sysconfig/vmagent
%{__install} -d -m 0755 %{buildroot}%{_sharedstatedir}/vmagent
%{__install} -p -D -m 0644 %{SOURCE610} %{buildroot}%{_unitdir}/vmalert.service
%{__install} -p -D -m 0644 %{SOURCE611} %{buildroot}%{_sysconfdir}/sysconfig/vmalert
%{__install} -p -D -m 0644 %{SOURCE620} %{buildroot}%{_unitdir}/vmauth.service
%{__install} -p -D -m 0644 %{SOURCE621} %{buildroot}%{_sysconfdir}/sysconfig/vmauth
%{__install} -p -D -m 0644 %{SOURCE700} %{buildroot}%{_sysconfdir}/victoria-metrics/vmagent.yml
%{__install} -p -D -m 0640 %{SOURCE701} %{buildroot}%{_sysconfdir}/victoria-metrics/auth.yml
%{__install} -d -m 0755 %{buildroot}%{_sysconfdir}/victoria-metrics/rules

%files
%{_unitdir}/vmagent.service
%config(noreplace) %{_sysconfdir}/sysconfig/vmagent
%dir %attr(-,vmagent,vmagent) %{_sharedstatedir}/vmagent
%{_unitdir}/vmalert.service
%config(noreplace) %{_sysconfdir}/sysconfig/vmalert
%{_unitdir}/vmauth.service
%config(noreplace) %{_sysconfdir}/sysconfig/vmauth
%dir %{_sysconfdir}/victoria-metrics
%dir %{_sysconfdir}/victoria-metrics/rules
%config(noreplace) %{_sysconfdir}/victoria-metrics/scrape.yml
%config(noreplace) %{_sysconfdir}/victoria-metrics/vmagent.yml
%config(noreplace) %attr(0640,root,vmauth) %{_sysconfdir}/victoria-metrics/auth.yml
%config(noreplace) %{_sysconfdir}/sysconfig/victoria-metrics
%{_sysusersdir}/victoria-metrics.conf
%{_unitdir}/victoria-metrics.service
%{_libexecdir}/victoria-metrics/
%{_bindir}/victoria-metrics
%{_bindir}/vmagent
%{_bindir}/vmalert
%{_bindir}/vmalert-tool
%{_bindir}/vmauth
%{_bindir}/vmbackup
%{_bindir}/vmrestore
%{_bindir}/vmctl
%dir %attr(-,victoria-metrics,victoria-metrics) %{_sharedstatedir}/victoria-metrics

%license LICENSE
%doc README.md

%changelog
%autochangelog
