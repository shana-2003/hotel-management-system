import {Interaction} from '@web/public/interaction';
import {registry} from '@web/core/registry';
import {rpc} from "@web/core/network/rpc";

export class FoodOrder extends Interaction {
    static selector = ".food_items";
    setup() {
        console.log("Started");
    }
    dynamicContent = {
         ".add_to_cart": {
            "t-on-click": () => this.orderFood()
        },
    };
    orderFood() {
            console.log("Starteddddd");
            const item = document.createElement("p");
            // this.name = document.querySelector(".food-name")
            // console.log(this.name)
            // item.innerText = this.name
            document.querySelector(".food-orders").appendChild(item);
            // const item = document.createElement("p");
    }
}
registry.category("public.interactions").add("hotel_management_system.food_order", FoodOrder);

