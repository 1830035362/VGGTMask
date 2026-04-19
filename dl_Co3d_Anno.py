from huggingface_hub import snapshot_download

# 下载数据集到指定目录，支持断点续传
snapshot_download(
    repo_id="JianyuanWang/co3d_anno",
    repo_type="dataset",  # 指定为数据集类型
    local_dir="/mnt/nas/datasets2/3D/CO3D_annotations",  # 替换为你的目标路径
    resume_download=True  # 启用断点续传
)
print("下载完成！")