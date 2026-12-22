pipeline {
    agent any
    environment {
        // Username+password credential with ID "dockerhub-creds" (Jenkins Credentials Manager)
        // Jenkins creates DOCKERHUB_USR and DOCKERHUB_PSW and masks them in the console log.
        DOCKERHUB  = credentials('dockerhub-creds')
        IMAGE_NAME = 'devops-app'
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Test') {
            steps {
                sh '''
                python3 -m venv venv
                . venv/bin/activate
                pip install -r requirements.txt
                pytest -v
                '''
            }
        }
        stage('Build & Push') {
            steps {
                sh '''
                docker build -t "$DOCKERHUB_USR/$IMAGE_NAME:$BUILD_NUMBER" -t "$DOCKERHUB_USR/$IMAGE_NAME:latest" .
                echo "$DOCKERHUB_PSW" | docker login -u "$DOCKERHUB_USR" --password-stdin
                docker push "$DOCKERHUB_USR/$IMAGE_NAME:$BUILD_NUMBER"
                docker push "$DOCKERHUB_USR/$IMAGE_NAME:latest"
                '''
            }
        }
    }
    post {
        always { sh 'docker logout || true' }
    }
}
