# Kubernetes: Getting to Know Container Orchestration

A common problem when developing an application is getting excited when it works well in our local environment, only to find out that when we run it on another computer or deploy it to production, it doesn't execute the way we expected. If it was working perfectly, shouldn't the same happen in other environments?

When this happens, people usually say, *"It works on my machine."* Because of this environment inconsistency problem, **containers** were created. Even so, when dealing with a complex problem, a single container may not be enough—we might need two or more, and we need a way to manage all of them.

There are tools designed to handle these scenarios, and integrating them well makes a big difference. In the market, we commonly use:

- **Docker:** one of the best tools for creating and running containers.
- **Kubernetes:** widely used for **orchestration**, which is the process of automating much of the effort required to run containerized services and workflows.

Let's learn more about them.

---

## What is Docker?

Docker is an open-source platform created in 2013 that can **store, build, distribute, and run containers**. It is one of the most widely used platforms for working with containers, both on desktop and in the cloud.

With Docker, it is possible to encapsulate all the dependencies a container needs to run—such as the application code, runtime, and required libraries—all unified into a single container that we can version and easily distribute.

A container is an unconventional form of virtualization. What does that mean? In conventional virtualization, such as creating a full virtual machine (VM), we have software installed on the host machine (for example, your computer) that manages those virtual machines.

This does not happen in container-based virtualization, because it does not virtualize the entire environment. It creates virtualization at the **operating system level** rather than the entire machine, leaving only what is necessary for the application. Therefore, it offers advantages such as being much lighter and consuming fewer resources than conventional virtualization.

---

## Understanding Kubernetes

*Kubernetes*, in Greek, means **helmsman** or **ship pilot**. It lives up to its name and is ideal for steering our containers to any environment we need. However, managing a set of containers is not an easy task without the right tool.

When we need to control a group of containers, we use orchestrators. Kubernetes is a container orchestrator that makes these tasks much easier because it can manage a **cluster** with multiple machines and, thanks to its architecture, becomes a very powerful tool.

Kubernetes manages a cluster basically divided into:

- **Master (Control Plane):** manages the cluster and keeps everything in the desired state.
- **Nodes (Workers):** responsible for executing the application.

Within the master, we can highlight some key components:

- **API Server:** responsible for receiving and executing commands.
- **Scheduler:** responsible for deciding where the **Pods** (which represent a capsule of containers) will run in the cluster.
- **Controller Manager:** maintains the state of the cluster as desired.

We create and manage all of this using a Kubernetes command-line tool called `kubectl`, which allows us to communicate with the Kubernetes API and make requests inside our cluster. So that `kubectl` can send the definitions we want and the Kubernetes API can interpret them, we use JSON or **YAML** files—the latter being the most common and simplest to work with, structured like the example below:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: pod-1
spec:
  containers:
    - name: nginx-container
      image: nginx:latest
```

In this example file, which we call `pod.yaml`, we are defining:

- **`apiVersion`:** specifies the API version being used.
- **`kind`:** defines what is being created (in this example, a `Pod`).
- **`metadata`:** defines metadata for the Pod (in this example, the name is `pod-1`).
- **`spec`:** contains the Pod specifications, such as the container name and the image to be pulled/loaded.

> You can check out the *Containers, Docker e Kubernetes* episode of *Hipster Ponto Tube*, where Paulo Silveira and Giovanni Bassi discuss this topic.

Of course, to manage these containers we need a clear structure. When handling multiple containers at the same time, we need an environment to organize them—and for that, we use **Pods**.

---

## Understanding Pods

A **Pod** is responsible for encapsulating containers. It is a Kubernetes abstraction that represents one or more containers (such as Docker containers).

When a Pod contains more than one container, **they can share storage, networking, and environment** within the same Pod, making communication between them much easier.

Because they are very useful for making applications scalable, we can use a Kubernetes **replication controller** to guarantee horizontal scalability as needed. This means Kubernetes can replicate an overloaded Pod to keep the application running smoothly, making the system more resilient and robust.

Having a Kubernetes replication controller is a major advantage:

- Besides scalability, it automatically adjusts the number of Pods—if there are more than needed, it reduces unnecessary Pods.
- If Pods fail, it automatically replaces them.

In this way, it acts as a supervisor to avoid wasting resources.

---

## What is Minikube?

We can build complex environments with Kubernetes and create robust applications capable of solving many problems. However, we don't always need all of that. If we only need a test environment, for example, do we need to build a complex architecture?

For these cases, we usually use **Minikube**, a lighter and simpler Kubernetes implementation that contains only a **single node**. This version still provides the basic operations for working with a cluster, making it very efficient for testing and local development.

---

## Persistent Volumes

We often say that data storage inside a container is **ephemeral**. This means that after deleting the container, we lose the data stored inside it. We can solve this in a Kubernetes cluster by using a **Persistent Volume (PV)**.

A **Persistent Volume** ensures that data remains intact even if the containers connected to it are deleted or terminated. When persistent storage is required, we create a **Persistent Volume Claim (PVC)**—a request for persistent storage—which mounts a volume inside the Pod.

Thus, in Kubernetes, persistent storage relies on two main components:

- **Persistent Volume (PV):** represents the storage resource itself.
- **Persistent Volume Claim (PVC):** represents the request made by a Pod to use that storage.

---

## Kubernetes in Data Engineering

Kubernetes is a great container management service, making it useful across many domains. In **Data Engineering**, where we often deal with complex problems that require **high scalability** and **reliability**, Kubernetes becomes an excellent option.

In Data Engineering, we have **Apache Airflow**, a very useful tool for orchestrating data workflows. We can use Airflow manually, but with Kubernetes we simplify many processes using features that reduce operational overhead.

When running Apache Airflow inside a cluster, for example, we can take advantage of Kubernetes scalability through features such as:

- **`KubernetesExecutor`:** runs each Airflow task in Kubernetes inside its own separate Pod.
- **`KubernetesPodOperator`:** creates and runs custom Pods directly in Kubernetes.

For these reasons, having Kubernetes as an ally can prevent major headaches by simplifying how we manage containers for our applications and data pipelines.