variable "active_release" {
  description = "Immutable WordPress export ID; upload and verify the artifact before activation."
  type        = string
  validation {
    condition     = can(regex("^[0-9]{14}-[a-f0-9]{16}$", var.active_release))
    error_message = "Supply a timestamp-random WordPress release ID."
  }
}

variable "reviewer_auth_sha256" {
  description = "SHA-256 of the owner's complete HTTP Authorization value. Never commit the credential or hash input file."
  type        = string
  sensitive   = true
  validation {
    condition     = can(regex("^[a-f0-9]{64}$", var.reviewer_auth_sha256))
    error_message = "Supply a SHA-256 hex digest via the private variable file."
  }
}

variable "publish_dns" {
  description = "Add only dev.myexit.com A/AAAA after origin and edge checks pass."
  type        = bool
  default     = false
}
