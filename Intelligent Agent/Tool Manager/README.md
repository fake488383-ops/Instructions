# Tool Manager

Yeh tamam 25 Engineers ke liye single centralized shared tools location hai. Tool Manager flat rahega; category-wise ya domain-wise folders nahi banenge.

## Tool Access and Installation Workflow

1. Har Engineer kisi tool ki zaroorat par pehle existing host tools aur isi Tool Manager mein compatible version check karega.
2. Agar compatible tool available ho, Engineer wahi shared installation use karega; duplicate copy install nahi karega.
3. Agar tool missing ho, Engineer requirement Intelligent Agent ko report karega.
4. Intelligent Agent task need, compatibility, dependencies, security, licensing aur permissions verify karke installation coordinate karega.
5. Connected IDE AI Agent authorized MCP `install_python_packages` capability se task-required Python packages directly isi Tool Manager root mein install karega.
6. Existing package/version ko reuse kiya jayega; conflicting version ko silently overwrite nahi kiya jayega.
7. Installation ke baad package metadata aur verification evidence `Intelligent Agent/Intelligent Engine/Runtime/tool_usage.json` mein record hoga.

## Supported Installation Scope

- Automated managed installation filhal Python packages ke liye implemented hai.
- Python package distribution files/folders Tool Manager root mein directly install hote hain; `run_project_command` is location ko `PYTHONPATH` mein add karta hai, aur global Python environment modify nahi hota.
- Existing system/host CLI tools discover aur reuse kiye ja sakte hain.
- Arbitrary desktop applications, global CLI installers aur non-Python installers is MCP package installer ke scope mein nahi hain. Unhein installed/managed claim nahi kiya jayega jab tak unke liye separate authorized installer capability aur live evidence na ho.

## Canonical Runtime Path

Usage metadata ka exact path `Intelligent Agent/Intelligent Engine/Runtime/tool_usage.json` hai. Tamam code aur documentation references isi casing ko use karte hain; case-sensitive filesystems par `Runtime` aur `runtime` mukhtalif paths hain.

## Actual Usage Tracking

- Har managed tool ki actual invocation ke baad connected AI Agent MCP `record_managed_tool_usage` call karega.
- Record mein tool name, Engineer, task ID, invocation evidence, last-used timestamp aur usage count update honge.
- Sirf installation ya discovery ko actual usage nahi maana jayega.
- 30-day inactivity `last_used_at` se calculate hogi; never-used package ke liye installation timestamp initial baseline hoga.

## Automatic 30-Day Cleanup

1. Intelligent Engine startup/workflow entry par 30 din se unused managed packages identify karega.
2. Connected AI Agent eligible candidates ke liye MCP `cleanup_unused_managed_tools` invoke karega.
3. Call mein active task, active consumer, rollback aur current task requirement ki tool-name lists evidence ke saath di jayengi. Empty list sirf verified-clear check ke liye use hogi, aur cleanup call mein live safety-check evidence required hai.
4. Cleanup reverse dependencies aur project dependency manifests bhi scan karega.
5. Sirf woh Python distribution files remove hongi jo verified taur par isi Tool Manager ke andar us package ki ownership mein hain.
6. Agar active task/consumer, rollback, current task requirement, reverse dependency, project reference, missing metadata ya unknown safety condition ho, package retain hoga.
7. Successful removal ke baad usage metadata record bhi update hoga.
8. Global/system tools, user-installed software aur desktop applications is cleanup se kabhi remove nahi honge.

Cleanup Engine/connected workflow ke invoke hone par run hoti hai. Yeh background Windows service nahi; host aur Engine band hon toh cleanup execute nahi ho sakti.

## Folder Rules

- Tamam managed tools aur Python distributions isi Tool Manager root ke andar directly visible honge.
- Category-wise, domain-wise, `Tools/`, `Installer/`, `Registry/` ya kisi aur management subfolder ka structure nahi banega.
- Python packages ke apne import folders aur `.dist-info` metadata isi root ke direct entries ho sakte hain; yeh package ki installation structure hai, category folders nahi.
- Usage metadata Tool Manager ke bahar Intelligent Engine runtime mein rahega.
- Har Engineer shared installation use karega; separate Engineer-local tool copies maintain nahi hongi.
