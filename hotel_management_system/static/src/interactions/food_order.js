import {Interaction} from '@web/public/interaction';
import {registry} from '@web/core/registry';
import {useService} from "@web/core/utils/hooks";
import {rpc} from "@web/core/network/rpc";

export class FoodOrder extends Interaction {
    static selector = ".food_items";


    setup() {
        console.log("Started");
        this.addedIds = new Set();
        this.cart = []

    }

    dynamicContent = {
        ".add_to_cart": {
            "t-on-click": (ev) => this.orderFood(ev)
        },
        ".confirm_button": {
            "t-on-click": () => this.confirmOrder()
        },
    };

    orderFood(ev) {
        const button = ev.currentTarget;
        const id = button.dataset.foodId;

        if (this.addedIds.has(id)) {
            return;
        }
        this.addedIds.add(id);

        const imageBinary = button.dataset.foodImage;
        const name = button.dataset.foodName;
        const price = button.dataset.foodPrice;
        let quantity = 1;
        const cartItem = {
            'id':id,
            'name': name,
            'price': price,
            'quantity': quantity,
            'subtotal': price * quantity,
        }
        this.cart.push(cartItem);

        const card = document.createElement("div");
        card.className = "d-flex align-items-center justify-content-between p-1 mb-3 border rounded bg-white shadow-sm";
        const leftGroup = document.createElement("div");
        leftGroup.className = "d-flex align-items-center gap-3";
        const img = document.createElement("img");
        img.src = `data:image/png;base64,${imageBinary}`;
        img.className = "rounded object-fit-cover";
        img.style.width = "50px";
        img.style.height = "50px";
        const info = document.createElement("div");
        const title = document.createElement("h6");
        title.className = "mb-0 fw-bold";
        title.textContent = name;
        const unitPrice = document.createElement("small");
        unitPrice.className = "text-muted";
        unitPrice.textContent = `$${price}`;
        info.append(title, unitPrice);
        leftGroup.append(img, info);
        const rightGroup = document.createElement("div");
        rightGroup.className = "d-flex align-items-center gap-3";
        const btnGroup = document.createElement("div");
        btnGroup.className = "btn-group btn-group-sm";
        btnGroup.setAttribute("new", "group");
        const btnMinus = document.createElement("button");
        btnMinus.type = "button";
        btnMinus.className = "btn btn-outline-secondary";
        btnMinus.textContent = "-";
        const qtyDisplay = document.createElement("span");
        qtyDisplay.className = "btn btn-light disabled text-dark fw-bold";
        qtyDisplay.style.minWidth = "35px";
        qtyDisplay.textContent = quantity;
        const btnPlus = document.createElement("button");
        btnPlus.type = "button";
        btnPlus.className = "btn btn-outline-secondary";
        btnPlus.textContent = "+";
        btnGroup.append(btnMinus, qtyDisplay, btnPlus);
        const subtotal = document.createElement("span");
        subtotal.className = "fw-bold text-primary text-end";
        subtotal.style.minWidth = "65px";
        subtotal.textContent = `$${(price * quantity)}`;
        rightGroup.append(btnGroup, subtotal);
        card.append(leftGroup, rightGroup);
        btnPlus.addEventListener("click", () => {
            quantity++;
            cartItem.quantity = quantity;
            cartItem.subtotal = price * quantity;
            qtyDisplay.textContent = quantity;
            subtotal.textContent = `$${(price * quantity)}`;

        });


        console.log(quantity)
        btnMinus.addEventListener("click", () => {
            if (quantity > 1) {
                quantity--;
                cartItem.quantity = quantity;
                cartItem.subtotal = price * quantity;
                qtyDisplay.textContent = quantity;
                subtotal.textContent = `$${(price * quantity)}`;
            }
        });

        document.querySelector(".food-orders").appendChild(card);
    }

    async confirmOrder() {
        console.log(this.cart)
       {
            const data = await this.waitFor(rpc("/website/foodorders/create", {
                    'cart': this.cart,
                }
            ));
            window.location.href = "/website/foodorder/success";
        }

    }
}

registry.category("public.interactions").add("hotel_management_system.food_order", FoodOrder);
