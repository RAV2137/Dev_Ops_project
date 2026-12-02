# K3s Quick Reference

## K3s configuration

The default K3s configuration file is `/etc/rancher/k3s/config.yaml`. The kubeconfig used by `kubectl` is `/etc/rancher/k3s/k3s.yaml`.

## Start K3s

```bash
sudo systemctl start k3s
sudo systemctl status k3s
```

## Configure kubectl

To use the K3s kubeconfig as your current user:

```bash
mkdir -p ~/.kube
sudo cp /etc/rancher/k3s/k3s.yaml ~/.kube/config
sudo chown "$(id -u):$(id -g)" ~/.kube/config
kubectl get nodes
```

The kubeconfig grants administrative access; keep it private. For remote access, change the server address in your copy to the K3s server's reachable IP address or hostname.

## Import a locally built image

Build the image on the K3s host, or transfer the archive there before importing. Replace `moja-apka:dev` with your image name and tag.

```bash
docker save moja-apka:dev -o /tmp/moja-apka.tar
sudo k3s ctr images import /tmp/moja-apka.tar
rm /tmp/moja-apka.tar

sudo k3s ctr images ls | grep moja-apka
```

Use the same image name and tag in your workload manifest. Set `imagePullPolicy: IfNotPresent` (or `Never`) to prevent Kubernetes from trying to pull this local image from a registry.

## Apply Kubernetes manifests

```bash
kubectl apply -f <manifest-file-or-directory>
```

## Inspect resources in `mock-server`

```bash
kubectl get pods -n mock-server
kubectl get services -n mock-server
kubectl get endpoints -n mock-server
```

Ensure the `mock-server` namespace exists before applying resources to it or querying it.

## Test the application

Choose the command that matches the resource and ports in your manifest. Run it in a terminal and leave it running while you test; stop it with `Ctrl+C`.

Forward directly to the Deployment:

```bash
kubectl port-forward -n mock-server deployment/mock-server 8000:8000
```

Or forward through the Service:

```bash
kubectl port-forward -n mock-server service/mock-server 8080:80
```

Access the application at `http://localhost:8000` or `http://localhost:8080`, respectively. The target port must match a port exposed by the selected resource.