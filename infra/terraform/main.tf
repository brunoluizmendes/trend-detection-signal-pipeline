provider "google" {
  project = var.project_id
  region  = var.region
}

resource "google_storage_bucket" "artifacts" {
  name          = "${var.project_id}-${var.environment}-trend-signals"
  location      = var.region
  force_destroy = true
}

resource "google_bigquery_dataset" "ops" {
  dataset_id = "trend_ops_${var.environment}"
  location   = var.region
}

resource "google_bigquery_dataset" "analytics" {
  dataset_id = "trend_signals_${var.environment}"
  location   = var.region
}

resource "google_cloud_scheduler_job" "hourly" {
  name        = "trend-signals-${var.environment}"
  description = "Hourly trend detection collection trigger"
  schedule    = "0 * * * *"
  time_zone   = "UTC"
  pubsub_target {
    topic_name = "projects/${var.project_id}/topics/trend-signals"
    data       = base64encode("{\"job\": \"trend-signals\"}")
  }
}
