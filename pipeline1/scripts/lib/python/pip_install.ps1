function pip_install($project_id) {
    # if ($project_id -ne "core") {
    #     WriteWarn "pip_install not yet implemented for projects other than p1."
    #     return
    # }
    
    if ($project_id -eq "core") {
        $package_name = "pipeline1"
        $project_root = "$P1_ROOT_WIN"
    } else {
        $package_name = $project_id
        $project_root = get_context $project_id 'project_roots'
        if (-not $project_root) {
            WriteWarn "Project root for $project_id not found in context. Aborting pip install."
            return
        }
    }

    if (!(pip list | Select-String -Pattern $package_name)) {
        python -m pip install --upgrade pip
        WriteInfo "Installing $package_name packages..."
        pip install -r "$project_root/requirements.txt" # todo: fix this
        WriteInfo "Installing $package_name as an editable package at $project_root..."
        pip install -e $project_root
    }
}
