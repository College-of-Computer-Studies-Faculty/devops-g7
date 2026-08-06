# The values that change per team / per run. Terraform asks for the ones without a default.

variable "region" {
  description = "AWS region — must match where your key pair lives."
  type        = string
  default     = "ap-southeast-1"
}

variable "instance_type" {
  description = "Instance size. t3.micro is free-tier eligible."
  type        = string
  default     = "t3.micro"
}

variable "key_name" {
  description = "Name of an existing EC2 key pair — the one you created in the console."
  type        = string
}

variable "ssh_cidr" {
  description = "Who may SSH in, as a CIDR. Your own IP, e.g. 203.0.113.4/32."
  type        = string
}

variable "project" {
  description = "Name prefix for the created resources."
  type        = string
  default     = "enrollment"
}

variable "workshop_tag" {
  description = "Tag put on every resource, so teardown is one filtered query."
  type        = string
  default     = "devops-workshop"
}
