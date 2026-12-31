import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_pwsh_binary(host):
    pwsh = host.run('/usr/bin/pwsh --version')
    assert pwsh.rc == 0
    assert pwsh.stdout.strip().startswith('PowerShell 7.')
