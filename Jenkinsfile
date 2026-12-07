pipeline {
    agent any

    environment {
        PROJECT_NAME = 'cyberguard'
        DOCKER_COMPOSE_FILE = 'docker-compose.yml'
    }

    stages {
        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Environment Setup') {
            steps {
                sh '''
                if [ ! -f .env ]; then
                    cp .env.example .env
                fi
                '''
            }
        }

        stage('Build & Deploy Containers') {
            steps {
                sh '''
                docker compose -f ${DOCKER_COMPOSE_FILE} down --remove-orphans
                docker compose -f ${DOCKER_COMPOSE_FILE} up -d --build
                '''
            }
        }

        stage('Health Check') {
            steps {
                sh '''
                sleep 10
                curl -f http://localhost/api/health || exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'CyberGuard three-tier stack deployed successfully!'
        }
        failure {
            echo 'Deployment failed. Check container logs with: docker compose logs'
        }
        always {
            sh 'docker image prune -f'
        }
    }
}
