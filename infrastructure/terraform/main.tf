provider "azurerm" {
  features {}
}

# --- GenAI Security Scanner Foundation ---

resource "azurerm_resource_group" "sec" {
  name     = "rg-${var.project_name}-foundation-${var.environment}"
  location = var.location
}

# --- AI Security Network ---

resource "azurerm_virtual_network" "sec" {
  name                = "vnet-${var.project_name}-governance-${var.environment}"
  location            = azurerm_resource_group.sec.location
  resource_group_name = azurerm_resource_group.sec.name
  address_space       = ["10.170.0.0/16"]

  tags = {
    Environment = var.environment
    CostCenter  = "AI-Security"
  }
}

# --- Finding & Vulnerability Store (Postgres) ---

resource "azurerm_postgresql_flexible_server" "sec" {
  name                   = "psql-${var.project_name}-findings-${var.environment}"
  resource_group_name    = azurerm_resource_group.sec.name
  location               = azurerm_resource_group.sec.location
  version                = "13"
  administrator_login    = "secadmin"
  administrator_password = var.db_password
  storage_mb             = 32768
  sku_name               = "GP_Standard_D2ds_v4"
}

# --- Scan Engine Orchestration (Redis) ---

resource "azurerm_redis_cache" "sec" {
  name                = "redis-${var.project_name}-cache-${var.environment}"
  location            = azurerm_resource_group.sec.location
  resource_group_name = azurerm_resource_group.sec.name
  capacity            = 1
  family              = "C"
  sku_name            = "Standard"
  enable_non_ssl_port = false
  minimum_tls_version = "1.2"
}

# --- Attack Payload Store (Encrypted Storage) ---

resource "azurerm_storage_account" "payloads" {
  name                     = "st${var.project_name}attack${var.environment}"
  resource_group_name      = azurerm_resource_group.sec.name
  location                 = azurerm_resource_group.sec.location
  account_tier             = "Standard"
  account_replication_type = "GRS"
  enable_https_traffic_only = true
  min_tls_version          = "TLS1_2"

  network_rules {
    default_action             = "Deny"
    bypass                     = ["AzureServices"]
  }
}
