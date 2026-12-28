# COPR "make_srpm" entry point: make -f .copr/Makefile srpm outdir=<dir> spec=<path>
topdir := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))..)
spec ?= victoria-metrics.spec
outdir ?= $(topdir)

.PHONY: srpm
srpm:
	# COPR runs this as root in a minimal chroot; elsewhere the tools must already be there.
	if [ "$$(id -u)" = 0 ]; then dnf -y install git-core rpm-build rpmautospec rpmdevtools forge-srpm-macros systemd-rpm-macros; fi
	git config --global --get-all safe.directory | grep -qxF "$(topdir)" || git config --global --add safe.directory "$(topdir)"
	set -e; work=$$(mktemp -d); trap 'rm -rf "$$work"' EXIT; \
	cp $(topdir)/*.service $(topdir)/*.sysconfig $(topdir)/*.sysusers $(topdir)/*.sh "$$work"; \
	find $(topdir) -maxdepth 1 -name "*.yml" -exec cp {} "$$work" \; ; \
	rpmautospec process-distgit $(topdir)/victoria-metrics.spec "$$work/victoria-metrics.spec"; \
	spectool -g -C "$$work" "$$work/victoria-metrics.spec"; \
	rpmbuild -bs --define "_sourcedir $$work" --define "_srcrpmdir $(outdir)" "$$work/victoria-metrics.spec"
