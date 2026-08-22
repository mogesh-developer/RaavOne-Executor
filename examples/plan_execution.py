from raavone_executor import (
    ExecutionPlan,
    ExecutionStep,
    Executor,
)


def create_project(context, metadata):
    return "Project created"


def install_dependencies(context, metadata):
    return "Dependencies installed"


def run_tests(context, metadata):
    return "Tests passed"


def main():
    executor = Executor()

    executor.dispatcher.register(
        "create_project",
        create_project,
    )

    executor.dispatcher.register(
        "install_dependencies",
        install_dependencies,
    )

    executor.dispatcher.register(
        "run_tests",
        run_tests,
    )

    plan = ExecutionPlan(
        id="project-plan",
        steps=[
            ExecutionStep(
                id="step_1",
                name="Create project",
                action="create_project",
            ),
            ExecutionStep(
                id="step_2",
                name="Install dependencies",
                action="install_dependencies",
                dependencies=["step_1"],
            ),
            ExecutionStep(
                id="step_3",
                name="Run tests",
                action="run_tests",
                dependencies=["step_2"],
            ),
        ],
    )

    result = executor.execute(plan)

    print(f"Plan: {result.plan_id}")
    print(f"Status: {result.status.value}")

    for step in result.step_results:
        print(
            f"{step.step_id}: "
            f"{'PASS' if step.success else 'FAIL'}"
        )
        print(f"  Output: {step.output}")


if __name__ == "__main__":
    main()