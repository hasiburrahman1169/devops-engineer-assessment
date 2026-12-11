#!/bin/bash
set -eux
dnf update -y
dnf install -y docker
systemctl enable docker
systemctl start docker
usermod -aG docker ec2-user
echo 'Docker installation completed successfully'
