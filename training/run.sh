export CUDA_VISIBLE_DEVICES=4
export PATH=/home/ysy/miniforge3/envs/sam2/bin:$PATH
torchrun --nproc_per_node=1 launch.py