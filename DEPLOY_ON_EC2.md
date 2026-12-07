# Deploying CyberGuard on AWS EC2

## 1. Launch an EC2 Instance
1. Open the **AWS Management Console** -> **EC2** -> **Launch Instance**.
2. Choose **Ubuntu Server 24.04 LTS (HVM)** (`t2.micro` or `t3.small`).
3. Configure **Security Group** inbound rules:
   - **SSH (22):** Your IP
   - **HTTP (80):** `0.0.0.0/0` (for the Nginx frontend)
   - **Custom TCP (8080):** Your IP (optional, if running Jenkins on the same host)
4. Launch the instance and connect via SSH:
   ```bash
   ssh -i your-key.pem ubuntu@<EC2_PUBLIC_IP>
   ```

## 2. Install Docker & Docker Compose
Run the following commands on your Ubuntu EC2 instance:
```bash
sudo apt-get update && sudo apt-get upgrade -y
sudo apt-get install -y docker.io docker-compose-v2 git curl
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
newgrp docker
```

## 3. Clone Repository & Configure Environment
```bash
git clone <YOUR_GITHUB_REPO_URL>
cd cyberguard-project
cp .env.example .env
nano .env   # Update POSTGRES_PASSWORD with a strong password
```

## 4. Build and Start the Three-Tier Stack
```bash
docker compose up -d --build
```

## 5. Verify Deployment
- Check running containers:
  ```bash
  docker compose ps
  ```
- Test backend health via Nginx reverse proxy:
  ```bash
  curl http://localhost/api/health
  ```
- Open your browser and navigate to `http://<EC2_PUBLIC_IP>` to access the **CyberGuard Dashboard**.
