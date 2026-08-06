# The server you launched by hand — now described in code.
#
# In "Deploy by Hand" you clicked through the console to launch an instance and opened ports 22 and
# 80. Every click was manual and unrepeatable. This file is that same server as *code*: run it and
# Terraform builds exactly this, every time. Change a line, re-run, and it updates. Run destroy and
# it's all gone — no forgotten resources left running up a bill.
#
# You run this yourself with your team's AWS access (your facilitator may demo it first). The lab's
# README has the exact steps. Run it from this folder (infra/) in your app repo.

terraform {
  required_version = ">= 1.5"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region
}

# Always the latest Amazon Linux 2023 image, so this works in any region without hardcoding an AMI id.
data "aws_ami" "al2023" {
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["al2023-ami-2023.*-x86_64"]
  }
}

# The security group you set up by hand: SSH from your IP, HTTP from anywhere.
resource "aws_security_group" "enrollment" {
  name        = "${var.project}-sg"
  description = "SSH from your IP; HTTP from anywhere"

  ingress {
    description = "SSH"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = [var.ssh_cidr]
  }

  ingress {
    description = "HTTP"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    description = "All outbound"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    workshop = var.workshop_tag
  }
}

# The instance — the same t3.micro on Amazon Linux 2023, with Docker installed at boot.
resource "aws_instance" "enrollment" {
  ami                    = data.aws_ami.al2023.id
  instance_type          = var.instance_type
  key_name               = var.key_name
  vpc_security_group_ids = [aws_security_group.enrollment.id]

  # "Automating server setup": the Docker install you typed by hand now happens automatically,
  # the same way, on every instance this file creates.
  user_data = <<-EOT
    #!/bin/bash
    dnf install -y docker
    systemctl enable --now docker
    usermod -aG docker ec2-user
  EOT

  tags = {
    Name     = var.project
    workshop = var.workshop_tag
  }
}
