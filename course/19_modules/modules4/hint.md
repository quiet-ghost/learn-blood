The code in `app/modules4.blood` is already right. The method it calls belongs to another
package, and which packages the shop uses is written in a manifest, not in the code.
Open `app/package.blood` and add a `deps` list naming the package you need.
