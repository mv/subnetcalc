
# Doing the calculation

A given `cidr` can be subdivided into different prefixes: `/24`, `/23`, `/22` and so on.

Each configuration file will define `layers` that will translate into a number of subnets of the some size or prefix. In most simple configurations, every `layer` of subnets in a VPC have the same size of `/24`.

![default](../imgs/subnetcalc.operation.1.png)

When all layers have the same prefix size, subnet allocation is easy and defined by allocating subnets sequentially. When `layers` have different sizes, an operation of doing a 'supernet' of a 'subnet' is needed.


![Operations](../imgs/subnetcalc.operation.2.png)


## Operation `SAMENET`

Calculation is done by sequentially allocating subnets of `/24` size, and marking a `subnet_next` as an entry point for the next `layer` to be allocated.


![Oper samenet](../imgs/subnetcalc.operation.samenet.1.png)

## Operation `SUPERNET`

When the next `layer` has a prefix size larger than the previous one, a `supernet` operation must be done. In this example, from `/24` to `/22`

In this case, `subnet_next` is the marker that will be used to calculate the equivalent position under the new `/22` prefix to be used. This new position is the `supernet` of `subnet_next`.

Doing a `supernet + 1` will position to the next free available subnet in the new `layer`. After the allocation is done, `subnet_next` is moved to the end of the `/22` `layer`.


![Oper supernet](../imgs/subnetcalc.operation.supernet.1.png)

## Operation `SUBNET`

Following the same approach, when the next `layer` has a prefix size smaller than the previous one, a `subnet` operation must be done. In this example, from `/24` to `/26`.

In this case, `subnet_next` is the marker that will be used to calculate the new prefix to be used.

Because `subnet_next` is the already available, it is ready for allocation under the new `/26` prefix. After allocation is done, `subnet_next` is moved to the end of the `/26` `layer`.

![Oper subnet](../imgs/subnetcalc.operation.subnet.1.png)


# Troubleshooting

To get into the details of a specific command run:

     ## Logging
     $ bin/subnetcalc data/example-1.json -l

     2023-07-27 10:37:35,836 [logging.log_init] INFO: LOGLEVEL=info
     2023-07-27 10:37:35,836 [cli.run] INFO: Log: enabled
     2023-07-27 10:37:35,837 [core.__init__] INFO: Using cidr:[10.100.128.0/18]
     2023-07-27 10:37:35,837 [core.__init__] INFO: Using region:[us-east-2]
     2023-07-27 10:37:35,837 [core.__init__] INFO: Using verbose:[False]
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [0]. ________________________________________
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [0]. Layer_prefx: [10.100.128.0/24,...
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [0]. Oper       : SAME NET: /24 to /24
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [0]. Index curr : [0]
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [0]. Results    : [10.100.128.0/24,...
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [0]. Subnet next: [10.100.131.0/24]
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [1]. ________________________________________
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [1]. Layer_prefx: [10.100.128.0/21,...
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [1]. Oper       : SUPERNET: /24 to /21
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [1]. Index curr : [1]
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [1]. Results    : [10.100.136.0/21,...
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [1]. Subnet next: [10.100.160.0/21]
     2023-07-27 10:37:35,837 [core._do_calc] INFO: layer: [2]. ________________________________________
     ...

The Visual calculator tables shown in the images can be used from the following URLs:

- [Supernet calculator](https://www.davidc.net/sites/default/subnets/subnets.html?network=10.100.128.0&mask=18&division=51.f399c9c4e9c40)
- [Subnet calculator](https://www.davidc.net/sites/default/subnets/subnets.html?network=10.100.128.0&mask=18&division=51.f399c9c4e9c40)
