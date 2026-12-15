# Containers and Docker: Packaging, Isolation, and Management

## 1. Docker Fundamentals and Installation

### 1.1 What Containers Are and How They Work
* **Definition & Purpose:**
  * A container is a standardized unit of software that packages application code with all of its dependencies so it runs quickly, reliably, and consistently across different computing environments.
* **What Makes Up an Application:**
  * **Source Code:** The application logic written in a programming language (such as Python or Java) to solve a specific problem.
  * **Dependencies:** External libraries, frameworks, and runtime versions required by the code (for example, a specific Python version and packages like Flask).
  * **Configuration:** Environment variables and config files that change by environment (such as database endpoints or an `APP_ENV` variable defaulting to `"dev"`).
* **How Containers Help:**
  * Group code, runtime dependencies, and environment setup into a single unit so behavior stays consistent from local development to testing and production.
* **Key Characteristics of Containers:**
  * **Isolated:** Runs separately from other applications on the same host without interfering with them.
  * **Portable:** Moves across local machines, servers, cloud platforms, and operating systems—much like standard shipping containers fit trucks, trains, and ships.
  * **Independent & Ephemeral:** Lightweight to create, stop, destroy, and recreate without heavy side effects.
  * **Self-Contained:** Carries its needed dependencies rather than relying on manual setup on every host.

### 1.2 History and Evolution of Containers
* **Early Roots & `chroot` (~1970s–1979):**
  * Shared mainframes created an early need to isolate processes and users on the same host.
  * Introduced around 1979 with UNIX Version 7, `chroot` changed a process's apparent root directory to a subdirectory, isolating only the filesystem (without network, user, or CPU isolation).
* **BSD & Early Linux Isolation (2000–2005):**
  * **FreeBSD Jails (~2000):** Extended `chroot` on FreeBSD to isolate processes, users, filesystems, and network within a shared kernel, though limited to the BSD ecosystem.
  * **Linux VServer (2001):** Brought isolated environments to Linux via a modified kernel patch, requiring high Linux expertise and complex maintenance.
  * **Solaris Zones (2004):** Partitioned Oracle Solaris into a Global Zone and isolated Non-Global Zones with fast environment replication, restricted to Solaris.
  * **OpenVZ (2005):** Isolated Linux environments using a custom kernel patch and management tools, scaling commercially for VPS hosting.
* **Native Linux Primitives & LXC (2006–2008):**
  * **cgroups & namespaces (2006–2008):** Native Linux kernel features—`cgroups` limit and account for hardware resources (CPU, memory, disk I/O, process count), while `namespaces` logically isolate views such as processes and networking.
  * **LXC (2008):** Combined `namespaces` and `cgroups` into user-friendly Linux container tools without needing custom kernel patches.
* **Docker, Standardization & Orchestration (2013–Present):**
  * **Docker (2013):** Started on top of LXC and popularized containers for developers through simplicity, layered/versioned images, and centralized image registries.
  * **LibContainer, `runc` & OCI (2014–2015):** Docker introduced `libcontainer` (evolving into `runc`), helping shape the **Open Container Initiative (OCI)** standards for container runtimes and image formats.
  * **Orchestration & Modern Adoption:** Tools like **Kubernetes** (from 2014 onward) addressed managing containers at scale, making containerized isolation standard across cloud, PaaS, and serverless platforms.

### 1.3 Docker Architecture
* **Client-Server Architecture:**
  * **Docker Client:** The primary way to interact with Docker (such as via CLI commands), sending instructions to the daemon.
  * **Docker Daemon (`dockerd`):** Runs on the host (locally or remotely), listens to the Docker REST API, and creates/manages Docker objects in the background.
* **Core Workflow Commands:**
  * `docker build`: Instructs the daemon to build an image from a `Dockerfile`.
  * `docker pull`: Downloads an image from a registry to the local host.
  * `docker run`: Asks the daemon to start a container from a specified image.
* **Registry:**
  * Centralized storage for sharing and distributing container images (public or private), such as **Docker Hub** (the default registry), **AWS ECR**, or **Azure ACR**.
* **Key Docker Objects:**
  * **Images:** Immutable templates containing the filesystem, dependencies, and setup needed to create containers.
  * **Containers:** Runnable instances created from images, executing as isolated processes using Linux `namespaces` and `cgroups`.
  * **Volumes:** Mechanisms to persist data beyond a container's lifecycle.
  * **Networks:** Virtual networks that allow containers to communicate with one another and with external systems.

### 1.4 Containers vs. Virtual Machines
* **OS Structure (`Kernel` vs. `User Space`):**
  * **Kernel:** Interfaces with physical hardware (CPU, memory, disk).
  * **User Space:** Where applications and user interactions run, communicating with the kernel.
* **How Virtualization Differs:**
  * **Virtual Machines (VMs):** Virtualize full operating systems—each VM runs its own guest kernel and user space on top of a hypervisor and host infrastructure.
  * **Containers:** Do not virtualize a separate kernel; they share the host OS kernel and isolate at the OS/user-space level.
* **Footprint & Use Cases:**
  * Containers are typically lighter and use fewer resources than VMs because they do not duplicate a full guest OS for every instance.
  * Neither is universally better—VMs (such as cloud VM instances) and containers serve different infrastructure and workload needs.
* **Kernel Compatibility & Running Linux Containers on Windows:**
  * Because containers share the host kernel, container OS type must match the available kernel (Linux containers require a Linux kernel; Windows containers require a Windows kernel).
  * On Windows, running Linux containers relies on a lightweight virtual machine / hypervisor layer (such as WSL) to provide a Linux kernel.

### 1.5 Docker LibContainer and RunC
* **Historical Context:**
  * Emerged during an important transition phase in Docker's runtime architecture to provide greater control and flexibility over system resource management.
  * Integrated Linux kernel primitives—`cgroups` and `namespaces`—more directly and modularly to isolate containers and limit resource usage.
* **How LibContainer Works:**
  * Abstracted low-level system resource handling so container management became more standardized and less reliant on direct kernel patches or modifications.
  * Acted as a bridge between native Linux kernel features and higher-level container management, delegating tasks such as memory allocation, CPU control, and namespace organization.
  * Its modular design improved resilience and scalability when sharing host resources across isolated processes.
* **Transition to RunC & OCI Standardization:**
  * As container technologies matured, the push for a standardized runtime aligned with the **Open Container Initiative (OCI)** drove the evolution from LibContainer to **runc**.
  * **runc** serves as a lightweight command-line tool that runs containers according to OCI specifications, improving cross-platform interoperability and encouraging ecosystem-wide adoption of a shared runtime standard.
* **Practical CLI Example:**
  * Starting a container with a given ID via `runc`:
    ```bash
    runc run my-container-id
    ```
* **Impact on Standardization:**
  * Provided a native, standardized container execution layer that helped developers and DevOps engineers achieve consistent, reliable behavior across tools and production environments.


![alt text](architecture-docker.png)

## 2. Commands and Lifecycle

### 2.1 Working with Containers
* **Module Overview:**
  * Focuses on practical container workflows: core Docker CLI commands, container lifecycle states, and container management.
* **Topics Covered Ahead:**
  * Running interactive containers versus background (detached) containers.
  * Inspecting containers and reading container logs.
  * Working with **Docker Hub** as the main image registry, understanding images and tags, and applying them in practice.

### 2.2 Container Lifecycle
* **Main Process & Ephemeral Nature:**
  * A container runs a main process—if that process exits or dies, the container stops.
  * Processes can run continuously (such as web servers or long-running apps) or exit after completing a single task (such as a short-lived script or `"Hello World"` output).
* **Container States:**
  * **`created`:** Filesystem, network setup, and container resources are provisioned, but the main process has not started yet (`docker create`).
  * **`running`:** The container is active and its main process is executing (`docker run`, or starting a created/stopped container).
  * **`paused`:** The container's main process is temporarily frozen/suspended on the host.
  * **`restarting`:** The container is restarting automatically based on its configured restart policy after exiting.
  * **`exited`:** The main process has finished; the container remains on disk in a stopped state until removed.
  * **`dead`:** A rare state where container removal was attempted but could not complete cleanly, typically due to an external issue.
* **`docker create` vs. `docker run`:**
  * `docker create` provisions the container without starting its main process.
  * `docker run` combines creating the container and starting its main process.
* **Removing Containers (`docker rm`):**
  * Stopped containers persist until explicitly deleted, making removal (`docker rm`) a standard part of managing the container lifecycle.

### 2.3 Basic Docker CLI Commands
* **How the Docker CLI Works:**
  * Command-line interface used in the terminal to send requests to the Docker Daemon, which performs the requested operations and returns output to the terminal.
* **Command Structure:**
  * Follows the pattern `docker <object> <action>` (for example, `container` or `image` as the target object, and `ls` as the action to list).
* **Common Listing & Terminal Commands:**
  * `docker container ls`: Lists currently running containers.
  * `docker container ls -a`: Lists all containers, including stopped or exited ones (showing ID, image, command, creation time, and status such as `exited`).
  * `docker image ls`: Lists local Docker images.
  * `clear`: Clears the terminal screen.
* **What Happens During `docker run hello-world`:**
  1. Checks if the `hello-world` image already exists locally.
  2. Pulls the image from the default registry (Docker Hub) if it is not found locally.
  3. Creates and starts a container from the image, running its main process (`"Hello from Docker"`).
  4. Stops the container once the main process finishes, leaving it in an `exited` state until removed.

### 2.4 Managing Containers I & II
* **Creating & Naming Containers:**
  * `docker create <image_name>` / `docker create nginx` (or `docker container create`): Provisions the container structure (filesystem, network config, `namespaces`, and `cgroups`) from a base image in `created` state without starting the main process (pulls the image if not local, assigns a random name if omitted).
  * `docker create --name alura nginx`: Creates a container with a custom name (`--name`).
  * `docker run <image_name>` / `docker run --name container-run nginx`: Combines `docker create` and `docker start` in a single step, attaching to foreground output/logs (`Ctrl+C` stops the process and exits).
* **Inspecting & Listing Containers:**
  * `docker ps` / `docker container ls`: Lists running containers.
  * `docker ps -a` / `docker container ls -a` / `--all`: Lists all containers, including `created` and `exited` ones.
  * `docker info`: Shows daemon and container status counts (running, paused, stopped).
* **Controlling Container Execution:**
  * `docker start <container_id|name>`: Starts an existing `created` or stopped container and activates its main process while keeping its configuration (`docker start` does not create a new container).
  * `docker pause <container_id|name>`: Keeps the main process in memory on the host while freezing/suspending its execution without CPU allocation.
  * `docker unpause <container_id|name>`: Thaws/resumes a paused process without stopping it or starting a new process.
  * `docker stop <container_id|name>`: Sends a stop signal to terminate the main process cleanly (allowing the app to close connections and save state), moving the container to `exited`.
  * `docker restart <container_id|name>`: Stops and starts the existing main process without recreating the container (useful when an app hangs or for testing behavior).
* **Removing Containers:**
  * `docker rm <container_id|name>` (or `docker container rm`): Removes stopped/exited containers from the host without deleting the underlying base image; accepts multiple IDs or names separated by spaces.
  * `docker rm -f <container_id|name>`: Forces removal of a running container, though stopping first (`docker stop` then `docker rm`) is preferred.
* **Ephemeral Mindset:**
  * Treat containers as disposable rather than permanent servers—replace failed containers, recreate to update images, and spin up additional instances to scale (especially in cloud and Kubernetes environments).

## 3. Basic Dockerfile and Instructions

### 3.1 Introduction to Creating Custom Images
* **Module Overview:**
  * Covers building custom container images using a `Dockerfile`, learning core instructions, and distinguishing `CMD` from `ENTRYPOINT`.
* **Configuration, Optimization & Publishing:**
  * Using environment variables inside a `Dockerfile`, managing ports, building custom images, and leveraging build cache.
  * Best practices including multi-stage builds for image optimization and using `.dockerignore`.
  * Publishing custom images to container registries and containerizing an application end to end.

### 3.2 Anatomy of a Dockerfile
* **What a `Dockerfile` Is:**
  * A plain-text build specification containing an ordered sequence of `INSTRUCTION arguments` lines used to build a custom Docker image.
  * Each instruction executed during a build generally creates a new layer in the resulting image.
* **General Syntax & Conventions:**
  * Follows `INSTRUCTION arguments` (for example, `COPY requirements.txt .`).
  * Docker recommends uppercase instructions to distinguish instructions from arguments clearly, even though lowercase is technically recognized.
* **Core Example Instructions:**
  * `FROM python:3.12`: Sets the base image for the build.
  * `WORKDIR /app`: Sets the working directory inside the container for subsequent instructions.
  * `COPY requirements.txt .` / `COPY . .`: Copies files from the build context into the container filesystem.
  * `RUN pip install -r requirements.txt`: Executes build-time commands inside the container (such as installing dependencies).
  * `EXPOSE 8000`: Documents the port the container will listen on at runtime.
  * `CMD ["python", "app.py"]`: Defines the default command executed when a container starts from the image.
* **Building & Running:**
  * `docker build` reads the `Dockerfile` and builds the image layers, which can then be used to run or start containers (`docker run`, `docker start`).

  ### 3.3 `CMD` vs. `ENTRYPOINT`
* **`CMD` (Default Command / Arguments):**
  * Defines the default command (or default arguments when paired with `ENTRYPOINT`) executed when a container starts via `docker run`.
  * Only the last `CMD` instruction in a `Dockerfile` takes effect.
  * Supports two forms: **exec form** (valid JSON array, e.g., `CMD ["python", "app.py"]`) and **shell form** (plain string command, e.g., `CMD python app.py`).
  * Can be overridden at runtime by passing a command after the image name in `docker run` (for example, `docker run -d python` overrides the default command).
* **`ENTRYPOINT` (Container Main Executable):**
  * Configures the main executable of the container, also supporting **exec form** (e.g., `ENTRYPOINT ["python", "app.py"]`) and **shell form** (e.g., `ENTRYPOINT python app.py`).
  * In exec form, arguments passed to `docker run` (or provided via `CMD`) are appended to the `ENTRYPOINT` executable.
* **Combining `ENTRYPOINT` and `CMD`:**
  * Setting `ENTRYPOINT ["python"]` and `CMD ["app.py"]` runs `python app.py` by default while allowing `CMD` arguments to be replaced at runtime when `docker run` supplies different arguments.

### 3.4 Core Dockerfile Instructions I
* **`FROM` (Base Image):**
  * Starts a build stage by specifying the base image (and optional tag, such as `FROM python:3.12`); defaults to the `latest` tag if omitted.
  * Multiple `FROM` instructions can appear in a multi-stage build (covered later in the course).
* **`RUN` (Build-Time Commands):**
  * Runs commands during image build and creates a new layer.
  * **Shell form:** `RUN apk update && apk add curl` (supports shell operators and variable expansion).
  * **Exec form:** `RUN ["apk", "add", "curl"]` (JSON array that executes the binary directly without a shell).
* **`COPY` vs. `ADD` (Adding Files & Directories):**
  * `COPY <src> <dest>` (e.g., `COPY app.py /app/app.py`): Copies local build-context files or directories into the image filesystem, automatically creating missing destination directories.
  * `ADD <src> <dest>`: Similar to `COPY`, but also extracts compressed `.tar` archives automatically into the destination and can fetch remote files from a URL (e.g., `ADD archive.tar.gz /app/`, `ADD https://example.com/file.txt /app/file.txt`).
* **`WORKDIR` (Working Directory):**
  * Sets the working directory (creating it automatically if absent) for subsequent instructions such as `COPY` and `RUN`, avoiding repetitive `cd` commands or manual directory creation (e.g., `WORKDIR /app`).

### 3.5 `CMD` vs. `ENTRYPOINT` in Practice
* **Building & Running a Custom Image with `CMD`:**
  * Using `FROM python:3.12-alpine`, `WORKDIR /app`, `COPY app.py .`, and `CMD ["python", "app.py"]`:
  * `docker build -t app-py .` builds the image from the build context (`.`) and tags it as `app-py` (`:latest` by default).
  * `docker images` lists local images.
  * `docker run app-py` runs `python app.py`, prints the output, and exits (`docker ps -a` shows the exited container).
* **Overriding `CMD` at Runtime:**
  * Adding a second script (`app2.py`) and rebuilding (`docker build -t app-py .`) adds a new layer for the new file.
  * Running `docker run app-py python app2.py` overrides the default `CMD` (`python app.py`) to run `python app2.py` instead.
* **Using `ENTRYPOINT` with `CMD` Defaults:**
  * Configuring `ENTRYPOINT ["python"]` and `CMD ["app.py"]` (`docker build -t app-entrypoint .`) fixes `python` as the executable and concatenates arguments passed to `docker run`.
  * `docker run --name app1 app-entrypoint:latest` runs `python app.py`.
  * `docker run --name app2 app-entrypoint:latest app2.py` keeps the `ENTRYPOINT` (`python`) and replaces only the `CMD` argument with `app2.py` (`python app2.py`).

### 3.6 Docker Image Layers & Build Cache
* **How Layers Work:**
  * During `docker build`, Docker stacks multiple layers into a final image, where instructions such as `FROM`, `COPY`, and `RUN` create new layers.
  * Each build step records filesystem changes (for example, copying files or installing packages) into a separate layer; combining all layers forms the complete image.
  * Modifying a file or instruction invalidates only that layer and subsequent dependent layers, leaving earlier unchanged layers intact.

  ![alt text](layers.png)

* **Key Benefits:**
  * **Build cache efficiency:** Unchanged layers are reused from cache instead of rebuilt, speeding up builds and reducing resource usage.
  * **Versioning & distribution:** Each layer has a unique identity, making image comparisons, change tracking, and sharing across registries straightforward.
* **Cache Optimization Best Practices:**
  * Place less volatile instructions (such as base images and dependency installations) near the top of the `Dockerfile` so downstream layers can be cached and reused when earlier steps stay the same.
  * Avoid commands that mutate state or produce unpredictable output unnecessarily, as they trigger cache misses and extra rebuilds—especially helpful for faster local iteration and CI/CD pipelines.

  ## 4. Persistence and Volumes

### 4.1 Introduction to Persistence and Volumes
* **Module Overview:**
  * Covers data persistence and Docker volumes, including the container writable layer, volume types, and creating/managing volumes.
* **Data Sharing, Backup & Practical Application:**
  * Sharing data across containers, backing up and restoring Docker volumes, and best practices for persistent data.
  * Hands-on practice running an application with a persistent database.

### 4.2 Creating and Managing Volumes I
* **Volume Management Commands:**
  * `docker volume create <volume_name>`: Creates a named Docker volume.
  * `docker volume ls`: Lists existing Docker volumes.
  * `docker volume inspect <volume_name>`: Displays detailed metadata in JSON format, including `Driver`, `Mountpoint` (such as `/var/lib/docker/volumes/<name>/_data`), `Name`, and `Scope`.
  * `docker volume rm <volume_name>`: Deletes a Docker volume.
* **Mounting with `--mount` in `docker run`:**
  * **Named volume (`type=volume`):** `docker run --mount type=volume,src=<volume_name>,dst=<container_path>` maps a managed Docker volume to a path inside the container.
  * **Bind mount (`type=bind`):** `docker run --mount type=bind,src=<host_path>,dst=<container_path>` maps a specific host directory/path into the container.
  * **Temporary memory mount (`type=tmpfs`):** `docker run --mount type=tmpfs,dst=<container_path>` writes data directly to host memory (no source path) and is discarded when the container stops rather than persisted on disk.