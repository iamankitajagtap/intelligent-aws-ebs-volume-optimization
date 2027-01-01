#  Intelligent EBS Volume Optimization Using Lambda, CloudWatch, SNS, DynamoDB & Step Functions

### Project Overview
Developed an **Automated AWS EBS Volume Optimization** solution using **Python, Boto3, and AWS Serverless Services** to identify and automate **GP2 to GP3 EBS volume conversion**. Implemented **AWS Lambda** and **Step Functions** for workflow orchestration, **EventBridge Scheduler** for scheduled automation, **DynamoDB** for conversion logging, and **Amazon SNS** for automated email notifications. Configured **IAM roles and policies** for secure service integration and used **Amazon CloudWatch** for execution monitoring and troubleshooting.

## 🛠️ Technologies Used

| AWS Service | Purpose |
|---|---|
| Amazon EC2 | Test environment |
| Amazon EBS | GP2 to GP3 volume conversion |
| AWS Lambda | Automation using Python and Boto3 |
| AWS Step Functions | Workflow orchestration |
| EventBridge Scheduler | Daily automated execution |
| Amazon DynamoDB | Conversion record storage |
| Amazon SNS | Email notifications |
| Amazon CloudWatch | Execution logs and monitoring |
| AWS IAM | Access management |

---

##  Architecture Overview

![alt text](<screenshots/Intelligent AWS EBS Optimisation Workflow.png>)

---

##  Project Structure

```text
Intelligent-EBS-Volume-Optimization/
│
├── lambda/
│   ├── find_gp2_volumes.py
│   ├── convert_gp2_to_gp3.py
│   ├── log_ebs_conversion.py
│   └── notify_ebs_conversion.py
│
├── step-functions/
│   └── workflow.json
│
├── architecture/
│
├── screenshots/
│
└── README.md
```

---

### Key Implementation Steps
1. Created an EC2 test instance and a 1 GiB GP2 EBS volume.
2. Tagged eligible volumes using `AutoConvert=true`.
3. Configured IAM roles and permissions for AWS service integration.
4. Created a DynamoDB table (`EBSOptimizationLogs`) to store conversion records.
5. Configured an SNS topic (`EBSOptimizationAlerts`) with email subscription.
6. Developed four Python-based Lambda functions for volume discovery, conversion, logging, and notifications.
7. Integrated Lambda functions using AWS Step Functions.
8. Configured EventBridge Scheduler for daily workflow execution.
9. Monitored Lambda executions using Amazon CloudWatch.
10. Verified EBS modification, DynamoDB records, and SNS email notifications.
   
# ⚙️ Deployment Steps

## Step 1: Launch an EC2 test instance.
 Select instance type: t3.micro & Configure storage: 8 GiB gp2
 ![alt text](screenshots/ec2-instance.png)

## Step 2 – Add AutoConvert Tag
1. Go to EC2 → Volumes and select your gp2 volume.
2. Open Tags → Manage tags → Add new tag.
3. Enter:
Key: AutoConvert
Value: true

## Step 3 – Create DynamoDB Table
1. Open DynamoDB Console → Go to Tables → Create table.
2. Enter:
   - Table name: EBSOptimizationLogs
   - Partition key: VolumeId (String)
![alt text](screenshots/dynamodb-table.png)

## Step 4 – Create SNS Topic
1. Create Standard topic: EBSOptimizationAlerts.
2. Add your email under Create subscription → Email.
3. Confirm via your inbox.
![alt text](screenshots/sns-subscription.png)
![alt text](screenshots/sns.png)

## Step 5 – Create IAM Role for Lambda
1. Go to IAM → Roles → Create role.
2. Select AWS service → Lambda.
3. Attach required EC2, DynamoDB, SNS, and CloudWatch permissions.

## Step 6 – Create FindGP2Volumes Lambda
1. Go to Lambda → Create function → Author from scratch.
2. Configure:
   - Name: FindGP2Volumes
   - Runtime: Python 3.12
   - Architecture: x86_64
   - Execution role: EBSOptimizationLambdaRole
3. Click Create function.
4. Replace lambda_function.py with the provided Python code.
5. Click Deploy.
   
Test: Create a test event and click Test.

Expected: Output displays the eligible gp2 volume ID.

![alt text](screenshots/find-vol.png)

## Step 7 – Create ConvertGP2ToGP3 Lambda
1. Go to Lambda → Create function → Author from scratch.
2. Configure:
   - Name: ConvertGP2ToGP3
   - Runtime: Python 3.12
   - Execution role: EBSOptimizationLambdaRole
3. Click Create function.
4. Replace the existing code with the provided Python code.
5. Click Deploy.

![alt text](screenshots/gp2-to-gp3.png)

## Step 8 – Create LogEBSConversion Lambda
1. Go to Lambda → Create function → Author from scratch.
2. Configure:
   - Name: LogEBSConversion
   - Runtime: Python 3.12
   - Execution role: EBSOptimizationLambdaRole
3. Click Create function.
4. Replace the existing code with the provided Python code.
5. Click Deploy.
   
![alt text](screenshots/log-ebs.png)

## Step 9 – Create Step Functions Workflow
1. Open Step Functions → Create state machine.
2. Select Write your workflow in code → Standard.
3. Paste the provided JSON workflow definition.
4. Name: EBSOptimizationWorkflow.
5. Configure IAM permissions to invoke all four Lambda functions.
6. Click Create state machine.
![alt text](screenshots/state-machine.png)


## Step 10 – Test Step Functions Workflow
1. Open EBSOptimizationWorkflow.
2. Click Start execution with input {}.
3. Wait for completion.
Expected: All four Lambda states show Succeeded, and the EBS volume changes to gp3.

![alt text](screenshots/state-execution.png)
![alt text](<screenshots/vol gp2-gp3.png>)

## Step 12 – Verify DynamoDB Logging
1. Open DynamoDB → EBSOptimizationLogs.
2. Select Explore table items.
3. Restart Step Functions execution.
4. Verify the new record contains VolumeId, PreviousType, VolumeType, Size, Region, Status, and Timestamp.
![alt text](screenshots/dynamodb-verify-vol.png)

## Step 13 -  Verify SNS Email
1. Open your subscribed email inbox.
2. Find the email with subject : EBS Volume Converted.
3. Verify the notification details.
![alt text](screenshots/sns-email.png)

## Step 14 - Configure EventBridge Scheduler to run your EBS optimization workflow automatically every day.
Step 1 – Create Schedule
1. Go to EventBridge → Scheduler → Create schedule.
2. Name: DailyEBSOptimization.
3. Select Recurring → Rate-based → 1 Day.
4. Choose your time zone and click Next.
   
Step 2 – Configure Target
1.  Select Templated targets → Step Functions – StartExecution.
2. Choose EBSOptimizationWorkflow.
3. Keep input as {}.
4. Click Next.
   
Step 3 – Configure Settings
1. Set Flexible time window to Off.
2. Set Schedule state to Enabled.
3. Click Next → Create schedule.
   
Expected Output: DailyEBSOptimization shows Enabled and runs your workflow daily.



## Step 15: Verify the schedule**

1. Open **EventBridge → Scheduler → Schedules**.
2. Open `DailyEBSOptimization`.
3. Verify:
   - Status: **Enabled**
   - Target: `EBSOptimizationWorkflow`
   - Schedule: Every 1 day
![alt text](screenshots/eventbridge1.png)
![alt text](screenshots/eventbridge2.png)

## Step 16 – Verify CloudWatch Logs
1. Open CloudWatch → Logs → Log groups.
2. Open each Lambda log group:
   - FindGP2Volumes
   - ConvertGP2ToGP3
   - LogEBSConversion
   - NotifyEBSConversion
3. Check the latest log streams for successful execution and errors.

![alt text](screenshots/cloudwatch.png)

#  Testing and Validation

| Test | Expected Result |
|---|---|
| GP2 volume discovery | Eligible tagged volumes identified |
| GP2 to GP3 conversion | Modification initiated |
| Step Functions | Execution succeeded |
| DynamoDB | Volume details recorded |
| SNS | Email notification received |
| EventBridge | Daily schedule enabled |
| CloudWatch | Lambda execution logs available |

---



#  Security Considerations

- Follow the principle of least privilege for IAM roles.
- Do not hardcode AWS access keys.
- Restrict access to EBS volumes and other resources.
- Keep SNS topic subscriptions limited to authorized recipients.
- Monitor Lambda execution logs using CloudWatch.

---

#  Learning Outcomes

Through this project, I gained practical experience with:

- AWS infrastructure automation using Python and Boto3.
- EBS volume management and GP2-to-GP3 modification.
- AWS Lambda function development.
- Step Functions workflow orchestration.
- EventBridge automated scheduling.
- DynamoDB integration.
- SNS email notifications.
- CloudWatch monitoring and troubleshooting.
- IAM roles and permissions.

---

##  Conclusion

This project demonstrates an automated AWS EBS volume optimization workflow using serverless services. It reduces manual effort by identifying eligible GP2 volumes, initiating GP3 modifications, recording execution details, and sending email notifications.

---

##  Author

**Ankita Jagtap**

AWS Cloud & DevOps Engineer