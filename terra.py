import subprocess

def terraform_run(init_command, plan_command):
    init_process = subprocess.run(init_command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(init_process.stdout.decode())
    print(f"Executed: {init_command}")

    plan_process = subprocess.run(plan_command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(plan_process.stdout.decode())
    print(f"Executed: {plan_command}")

directory = "/root/aws_terraform_code/my_terraform_infra"    
init_command = f"terraform -chdir={directory} init"  
plan_command = f"terraform -chdir={directory} plan"   
print(init_command)
print(plan_command)
terraform_run(init_command, plan_command)
