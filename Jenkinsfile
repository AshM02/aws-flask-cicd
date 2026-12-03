pipeline {
    agent any
 
    options {
        timestamps()
        disableConcurrentBuilds()
    }
 
    environment {
        IMAGE_NAME = "ashishm0220>/flask-ci-cd-demo"
        APP_HOST = "<APP_PRIVATE_IP>"
        APP_USER = "deployer"
    }
 
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
 
        stage('Unit Tests') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    python -m pip install --upgrade pip
                    pip install -r requirements.txt
                    python -m unittest -v
                '''
            }
        }
 
        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} .
                '''
            }
        }
 
        stage('Push Image') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_TOKEN'
                )]) {
                    sh '''
                        echo "$DOCKER_TOKEN" | docker login \
                          -u "$DOCKER_USER" --password-stdin
                        docker push ${IMAGE_NAME}:${BUILD_NUMBER}
                        docker logout
                    '''
                }
            }
        }
 
        stage('Deploy and Validate') {
            steps {
                sshagent(credentials: ['app-deploy-key']) {
                    sh '''
                        ssh -o BatchMode=yes \
                          ${APP_USER}@${APP_HOST} \
                          "/opt/ci-cd/deploy.sh ${IMAGE_NAME}:${BUILD_NUMBER}"
                    '''
                }
            }
        }
 
        stage('Smoke Test') {
            steps {
                sh '''
                    curl --fail --silent --show-error \
                      --retry 10 --retry-delay 2 --retry-connrefused \
                      http://${APP_HOST}:8080/health
                    curl --fail --silent --show-error \
                      http://${APP_HOST}:8080/
                '''
            }
        }
    }
 
    post {
        success {
            echo 'CI/CD pipeline completed successfully.'
        }
        failure {
            echo 'Pipeline failed. Review the failed stage and host logs.'
        }
        always {
            sh 'docker image prune -f || true'
        }
    }
}