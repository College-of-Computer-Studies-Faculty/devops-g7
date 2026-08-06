# What Terraform prints after it builds — so you don't go hunting in the console for the IP.

output "public_ip" {
  description = "The instance's public IP. Open http://<this> after you deploy the app."
  value       = aws_instance.enrollment.public_ip
}

output "ssh_command" {
  description = "Ready-made SSH command (swap in your key file name)."
  value       = "ssh -i <your-key>.pem ec2-user@${aws_instance.enrollment.public_ip}"
}
